"""Execução dos baselines Zeek e Suricata em container (D41, D77).

Cada execução usa uma execução do tcpmon sobre o mesmo pcap como **referência**: dela vêm o
pcap, o recorte no tempo, a grade de janelas (t0, W, número de janelas), τ_hs e o bloco
``avaliacao``. Assim a avaliação compara as mesmas janelas.

Os containers rodam sem rede (``--network none``), com o usuário local e só leitura no pcap.
Nada aqui conhece os monitores do tcpmon; a leitura de quadros é a mesma do tcpmon
(:func:`tcpmon.io.pcap_reader.quadros_captura`).
"""

from __future__ import annotations

import io
import json
import logging
import os
import subprocess
import tarfile
import time
from datetime import datetime
from pathlib import Path
from typing import Any

import dpkt
import yaml

from tcpmon.alerts import write_alerts
from tcpmon.baselines.conversao import Grade, alertas_suricata, alertas_zeek
from tcpmon.config import Config, config_hash
from tcpmon.io.pcap_reader import (
    PcapError,
    ReadCounters,
    arquivos_da_captura,
    quadros_captura,
    sha256_arquivo,
    sha256_captura,
)

log = logging.getLogger(__name__)

FERRAMENTAS = {"zeek": "Zeek", "suricata": "Suricata"}

# Script do projeto carregado pelo Zeek: grava em cada registro o instante de escrita
# (``network_time()``, isto é, tempo do pcap) e usa JSON. Sem números de experimento.
SCRIPT_ZEEK = """\
type TcpmonExt: record { write_ts: time &log; };
function tcpmon_ext(path: string): TcpmonExt { return TcpmonExt($write_ts=network_time()); }
redef Log::default_ext_func = tcpmon_ext;
redef LogAscii::use_json = T;
"""

# Envolve o comando da ferramenta: amostra a memória anônima do cgroup do container enquanto
# o processo vive e grava o pico (bytes) e o memory.peak do cgroup ao final.
_AMOSTRADOR = (
    '"$@" & p=$!; pico=0; '
    'while [ -d /proc/$p ] && [ "$(cut -d" " -f3 /proc/$p/stat)" != Z ]; do '
    "while read -r k v; do if [ \"$k\" = anon ] && [ \"$v\" -gt \"$pico\" ]; then pico=$v; fi; "
    "done < /sys/fs/cgroup/memory.stat; sleep $TCPMON_AMOSTRA; done; "
    "wait $p; rc=$?; echo $pico > /out/_mem_anon_pico; cat /sys/fs/cgroup/memory.peak > /out/_mem_peak 2>/dev/null; "
    "exit $rc"
)


class BaselineError(RuntimeError):
    """Falha na preparação, execução ou conversão de um baseline."""


def _cfg_baselines(cfg: Config) -> dict:
    b = cfg.raw.get("baselines")
    if not b:
        raise BaselineError("a configuração não tem o bloco 'baselines' (D77)")
    return b


def _docker(args: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(["docker", *args], capture_output=True, **kw)


def _docker_texto(args: list[str]) -> str:
    r = _docker(args, text=True)
    if r.returncode != 0:
        raise BaselineError(f"docker {' '.join(args)} falhou: {r.stderr.strip()}")
    return r.stdout


def _monte(origem: Path, destino: str, ro: bool = True) -> list[str]:
    # ``z``: rótulo SELinux compartilhado (Fedora); inofensivo sem SELinux.
    return ["-v", f"{origem.resolve()}:{destino}:{'ro,' if ro else ''}z"]


# --------------------------------------------------------------------------- entrada


def preparar_entrada(ref: dict, pasta_preparados: Path, leitura_ref: dict | None) -> tuple[Path, dict]:
    """Pcap que o baseline lê: o original, ou um pcap único com os mesmos quadros do tcpmon.

    Captura de um arquivo sem recorte vai direto. Captura em vários arquivos ou com
    ``inicio``/``fim`` é gravada uma vez em ``pasta_preparados`` e reaproveitada se o
    sidecar ``.json`` confere (sha256 da captura e recorte).
    """
    pc = ref["pcap"]
    caminho, inicio, fim = Path(pc["caminho"]), pc.get("inicio"), pc.get("fim")
    arquivos = arquivos_da_captura(caminho)
    if len(arquivos) == 1 and inicio is None and fim is None:
        return arquivos[0], {"preparado": False, "caminho": str(arquivos[0]), "quadros": None}

    pasta_preparados.mkdir(parents=True, exist_ok=True)
    nome = f"{pc['sha256'][:16]}-{inicio}-{fim}.pcap".replace(":", "")
    destino = pasta_preparados / nome
    sidecar = destino.with_suffix(".json")
    esperado = {"captura": str(caminho), "captura_sha256": pc["sha256"], "inicio": inicio, "fim": fim}
    if destino.exists() and sidecar.exists():
        meta = json.loads(sidecar.read_text(encoding="utf-8"))
        if all(meta.get(k) == v for k, v in esperado.items()) and meta.get("sha256") == sha256_arquivo(destino):
            log.info("pcap preparado reaproveitado: %s", destino)
            return destino, {"preparado": True, "caminho": str(destino), **meta}

    log.info("gravando pcap preparado %s (mesmos quadros do tcpmon)", destino)
    cont = ReadCounters()
    enlace = None
    tmp = destino.with_suffix(".parcial")
    with tmp.open("wb") as fh:
        escritor = None
        for ts, buf, lt in quadros_captura(caminho, cont, inicio, fim):
            if escritor is None:
                enlace = lt
                escritor = dpkt.pcap.Writer(fh, linktype=lt, snaplen=262144)
            elif lt != enlace:
                raise BaselineError(f"{caminho}: tipos de enlace diferentes entre arquivos ({enlace} e {lt})")
            escritor.writepkt(buf, ts)
    tmp.replace(destino)
    meta = {**esperado, "quadros": cont.lidos, "enlace": enlace, "sha256": sha256_arquivo(destino)}
    if leitura_ref is not None and leitura_ref.get("pacotes_lidos") != cont.lidos:
        raise BaselineError(
            f"o pcap preparado tem {cont.lidos} quadros, mas o tcpmon leu {leitura_ref.get('pacotes_lidos')}"
        )
    sidecar.write_text(json.dumps(meta, indent=2, ensure_ascii=False))
    return destino, {"preparado": True, "caminho": str(destino), **meta}


# --------------------------------------------------------------------------- execução


def _rodar_container(imagem: str, montagens: list[str], comando: list[str], pasta: Path, amostra_s: float) -> dict:
    args = [
        "run", "--rm", "--network", "none", "--user", f"{os.getuid()}:{os.getgid()}",
        "-e", f"TCPMON_AMOSTRA={amostra_s}", *montagens, *_monte(pasta, "/out", ro=False), "-w", "/out",
        "--entrypoint", "sh", imagem, "-c", _AMOSTRADOR, "sh", *comando,
    ]
    inicio = time.perf_counter()
    r = _docker(args, text=True)
    duracao = time.perf_counter() - inicio
    (pasta / "_stdout.txt").write_text(r.stdout or "", encoding="utf-8")
    (pasta / "_stderr.txt").write_text(r.stderr or "", encoding="utf-8")
    if r.returncode != 0:
        raise BaselineError(f"{imagem} terminou com código {r.returncode}; ver {pasta / '_stderr.txt'}")

    def ler(nome: str) -> int | None:
        p = pasta / nome
        try:
            return int(p.read_text().strip())
        except (OSError, ValueError):
            return None

    return {"tempo_parede_s": duracao, "mem_anon_pico_bytes": ler("_mem_anon_pico"), "mem_cgroup_peak_bytes": ler("_mem_peak")}


def _versao(imagem: str, comando: str) -> str:
    return _docker_texto(["run", "--rm", "--network", "none", "--entrypoint", "sh", imagem, "-c", comando]).strip()


def _rodar_zeek(bcfg: dict, pcap: Path, pasta: Path, amostra_s: float) -> tuple[dict, dict]:
    z = bcfg["zeek"]
    logs = pasta / "logs"
    logs.mkdir()
    (pasta / "tcpmon.zeek").write_text(SCRIPT_ZEEK, encoding="utf-8")
    montagens = _monte(pcap, f"/in/{pcap.name}") + _monte(pasta / "tcpmon.zeek", "/s/tcpmon.zeek")
    # Só scripts base (-b não é usado: o padrão carrega base/init-default; local.zeek não é carregado).
    # D80: -D zera as sementes do Zeek (sem isso cada processo sorteia as suas e a saída muda).
    deterministico = bool(z["deterministico"])
    opcao_d = "-D " if deterministico else ""
    medida = _rodar_container(
        z["imagem"], montagens, ["sh", "-c", f"cd /out/logs && zeek {opcao_d}-C -r /in/{pcap.name} /s/tcpmon.zeek"],
        pasta, amostra_s,
    )
    info = {"versao": _versao(z["imagem"], "zeek --version"), "imagem": z["imagem"], "deterministico": deterministico,
            "estados_conn": list(z["estados_conn"]), "protocolos_conn": list(z["protocolos_conn"]),
            "weird_artefatos": list(z["weird_artefatos"])}
    return medida, info


class _DumperTexto(yaml.SafeDumper):
    """Grava os escalares como vieram do BaseLoader; nó vazio volta a ser vazio (nulo)."""


def _repr_texto(dumper: yaml.SafeDumper, valor: str):
    if valor == "":
        return dumper.represent_scalar("tag:yaml.org,2002:null", "")
    return dumper.represent_str(valor)


_DumperTexto.add_representer(str, _repr_texto)


def _yaml_texto(conf: Any) -> str:
    return yaml.dump(conf, Dumper=_DumperTexto, sort_keys=False, default_flow_style=False, allow_unicode=True)


def _regras_suricata(s: dict, pasta: Path) -> dict:
    """Monta ``suricata.rules`` (ET Open conferido + eventos da imagem) e a configuração."""
    tar = Path(s["regras"])
    if not tar.exists():
        raise BaselineError(f"snapshot do ET Open ausente: {tar} (D77)")
    sha = sha256_arquivo(tar)
    if sha != s["regras_sha256"]:
        raise BaselineError(f"{tar}: sha256 {sha} difere do fixado na configuração ({s['regras_sha256']})")
    partes, arquivos = [], []
    with tarfile.open(tar) as t:
        membros = sorted((m for m in t.getmembers() if m.isfile() and m.name.endswith(".rules")), key=lambda m: m.name)
        for m in membros:
            partes.append(t.extractfile(m).read().decode("utf-8", errors="replace"))
            arquivos.append(m.name)
    embutidas = _docker_texto(
        ["run", "--rm", "--network", "none", "--entrypoint", "sh", s["imagem"], "-c",
         "for f in $(ls /usr/share/suricata/rules/*.rules | sort); do echo \"# == $f\"; cat $f; done"]
    )
    regras = pasta / "regras"
    regras.mkdir()
    (regras / "suricata.rules").write_text("\n".join(partes) + "\n" + embutidas, encoding="utf-8")

    # Configuração padrão da imagem, com duas mudanças só de saída (D77).
    etc = pasta / "etc"
    etc.mkdir()
    r = _docker(["run", "--rm", "--network", "none", "--entrypoint", "sh", s["imagem"], "-c", "tar -C /etc/suricata -cf - ."])
    if r.returncode != 0:
        raise BaselineError(f"não foi possível extrair /etc/suricata de {s['imagem']}")
    with tarfile.open(fileobj=io.BytesIO(r.stdout)) as t:
        t.extractall(etc, filter="data")
    # BaseLoader mantém todo escalar como texto (yes/no não viram true/false).
    conf = yaml.load((etc / "suricata.yaml").read_text(encoding="utf-8"), Loader=yaml.BaseLoader)
    for saida in conf["outputs"]:
        if "fast" in saida:
            saida["fast"]["enabled"] = "no"
        if "eve-log" in saida:
            saida["eve-log"]["types"] = [t for t in saida["eve-log"]["types"] if isinstance(t, dict) and "alert" in t]
    # D80: o tamanho dos blocos de remontagem é sorteado por padrão; fixo, a saída se repete.
    remontagem = conf["stream"]["reassembly"]
    remontagem["randomize-chunk-size"] = "yes" if s["remontagem_aleatoria"] else "no"
    conf["default-rule-path"] = "/regras"
    conf["rule-files"] = ["suricata.rules"]
    (etc / "suricata.yaml").write_text("%YAML 1.1\n---\n" + _yaml_texto(conf), encoding="utf-8")
    return {"regras": str(tar), "regras_sha256": sha, "regras_data": s.get("regras_data"),
            "arquivos_et_open": arquivos, "sids_artefatos": list(s["sids_artefatos"]),
            "remontagem_aleatoria": bool(s["remontagem_aleatoria"])}


def _rodar_suricata(bcfg: dict, pcap: Path, pasta: Path, amostra_s: float) -> tuple[dict, dict]:
    s = bcfg["suricata"]
    info = _regras_suricata(s, pasta)
    montagens = _monte(pcap, f"/in/{pcap.name}") + _monte(pasta / "etc", "/cfg") + _monte(pasta / "regras", "/regras")
    medida = _rodar_container(
        s["imagem"], montagens,
        # D80: com várias threads (autofp) a ordem entre fluxos muda de uma execução para outra.
        ["suricata", "-c", "/cfg/suricata.yaml", "-r", f"/in/{pcap.name}", "-l", "/out", "-k", "none",
         "--runmode", str(s["runmode"])],
        pasta, amostra_s,
    )
    texto_log = (pasta / "suricata.log").read_text(encoding="utf-8", errors="replace") if (pasta / "suricata.log").exists() else ""
    info["carga_regras"] = [l.strip() for l in texto_log.splitlines() if "rules successfully loaded" in l or "signatures processed" in l]
    info["versao"] = _versao(s["imagem"], "suricata -V")
    info["imagem"] = s["imagem"]
    info["runmode"] = str(s["runmode"])
    return medida, info


# --------------------------------------------------------------------------- orquestração


def executar_baseline(cfg: Config, ferramenta: str, referencia: str | Path, saida_base: str | Path | None = None) -> Path:
    """Roda um baseline sobre o pcap da execução de referência e grava a pasta da execução."""
    if ferramenta not in FERRAMENTAS:
        raise BaselineError(f"ferramenta desconhecida: {ferramenta!r} (use {', '.join(FERRAMENTAS)})")
    bcfg = _cfg_baselines(cfg)
    referencia = Path(referencia)
    ref = json.loads((referencia / "run.json").read_text(encoding="utf-8"))
    leitura_ref = None
    if (referencia / "counters.json").exists():
        leitura_ref = json.loads((referencia / "counters.json").read_text(encoding="utf-8")).get("leitura")

    hash_atual = sha256_captura(ref["pcap"]["caminho"])
    if hash_atual["sha256"] != ref["pcap"]["sha256"]:
        raise BaselineError(f"{ref['pcap']['caminho']}: sha256 difere do gravado na execução de referência")
    pcap, entrada = preparar_entrada(ref, Path(bcfg["preparados"]), leitura_ref)

    efetiva = {"ferramenta": ferramenta, "baselines": bcfg, "referencia": ref["run_id"], "pcap_sha256": ref["pcap"]["sha256"]}
    base = Path(saida_base or cfg.saida)
    run_id = f"{datetime.now():%Y%m%d-%H%M%S}-{config_hash(efetiva)}-{ferramenta}"
    pasta = base / run_id
    pasta.mkdir(parents=True)

    amostra_s = float(bcfg["amostragem_memoria_s"])
    grade = Grade(float(ref["t0"]), float(ref["janela_s"]))
    if ferramenta == "zeek":
        medida, info = _rodar_zeek(bcfg, pcap, pasta, amostra_s)
        alertas, conversao = alertas_zeek(
            pasta / "logs", info["estados_conn"], info["weird_artefatos"], grade, info["protocolos_conn"]
        )
    else:
        medida, info = _rodar_suricata(bcfg, pcap, pasta, amostra_s)
        alertas, conversao = alertas_suricata(pasta / "eve.json", info["sids_artefatos"], grade)

    write_alerts(pasta / "alerts.csv", run_id, alertas)
    quadros = leitura_ref.get("pacotes_lidos") if leitura_ref else entrada.get("quadros")
    n = int(ref["janelas_completas"])
    contadores = {
        "conversao": conversao,
        "alertas": len(alertas),
        "alertas_fora_das_janelas_completas": sum(1 for a in alertas if not 0 <= a.janela < n),
    }
    (pasta / "counters.json").write_text(json.dumps(contadores, indent=2, ensure_ascii=False))
    from tcpmon.pipeline import _git, _versoes  # mesma identificação de versão das execuções do tcpmon

    run: dict[str, Any] = {
        "run_id": run_id,
        "configuracao": FERRAMENTAS[ferramenta],
        "camadas": [],
        "baseline": {"ferramenta": ferramenta, **info, "entrada": entrada},
        "referencia": {"pasta": str(referencia), "run_id": ref["run_id"], "configuracao": ref["configuracao"]},
        "config_arquivo": cfg.origem,
        "config": ref["config"],  # avaliacao (tolerância, classes fora da conta) idêntica à da referência
        "git": _git(),
        "tau_hs_s": ref["tau_hs_s"],
        "servidores": ref.get("servidores"),
        "pcap": ref["pcap"],
        "rotulos": ref.get("rotulos"),
        "janela_s": ref["janela_s"],
        "t0": ref["t0"],
        "t_ultimo": ref.get("t_ultimo"),
        "janelas_completas": ref["janelas_completas"],
        "versoes": _versoes(),
        "desempenho": {
            "tempo_execucao_s": medida["tempo_parede_s"],
            "pacotes_lidos": quadros,
            "pacotes_por_segundo": quadros / medida["tempo_parede_s"] if quadros and medida["tempo_parede_s"] > 0 else None,
            "pico_fluxos_em_memoria": None,
            "pico_memoria_processo_mb": medida["mem_anon_pico_bytes"] / 2**20 if medida["mem_anon_pico_bytes"] else None,
            "pico_memoria_cgroup_mb": medida["mem_cgroup_peak_bytes"] / 2**20 if medida["mem_cgroup_peak_bytes"] else None,
            "medida_memoria": "pico da memória anônima do cgroup do container, amostrada (D77)",
            "amostragem_memoria_s": amostra_s,
        },
    }
    (pasta / "run.json").write_text(json.dumps(run, indent=2, ensure_ascii=False, default=str))
    log.info("%s: %d alertas em %.1fs", pasta, len(alertas), medida["tempo_parede_s"])
    return pasta


def verificar_docker() -> None:
    try:
        _docker_texto(["version", "--format", "{{.Server.Version}}"])
    except (OSError, BaselineError) as exc:
        raise BaselineError(f"Docker indisponível: {exc}") from None


__all__ = ["BaselineError", "FERRAMENTAS", "executar_baseline", "preparar_entrada", "verificar_docker", "PcapError"]
