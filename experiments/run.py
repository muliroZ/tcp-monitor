#!/usr/bin/env python3
"""Reproduz os resultados do zero com um único comando.

    python experiments/run.py --todos                 # todos os experimentos de configs/experiments/
    python experiments/run.py --config configs/experiments/lab.yaml
    python experiments/run.py --todos --gerar         # regenera também os pcaps do laboratório

Para cada configuração de experimento:
1. gera os pcaps do laboratório se não existirem (ou com --gerar); nos datasets reais
   (``experimento.agenda``), confere os pcaps e converte a agenda oficial em rótulos;
2. calibra k e k_scan no pcap de calibração (só benigno);
3. executa C1, C2 e C3 sobre o pcap de teste, cada uma num processo próprio (para que o pico
   de memória medido seja o da configuração);
4. avalia (tcpmon eval), repete a avaliação para cada valor de
   ``avaliacao.sensibilidade_tolerancia_s`` (D38) e faz a validação analítica (tcpmon analytic);
5. com ``experimento.baselines`` (D41/D77), roda Zeek e/ou Suricata sobre os mesmos quadros da
   C3 e avalia C3 × baselines à parte, em ``<avaliação>/baselines/`` (e no recorte, se houver);
   com ``baselines.<ferramenta>.repeticoes`` > 1, grava a faixa das métricas entre repetições (D80);
6. grava ``<saida>/experimento.json`` com as pastas produzidas.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "src"))

from tcpmon.baselines.execucao import FERRAMENTAS  # noqa: E402
from tcpmon.baselines.repeticoes import faixa  # noqa: E402
from tcpmon.config import load_config  # noqa: E402

TCPMON = [sys.executable, "-m", "tcpmon.cli"]


def rodar(cmd: list[str]) -> str:
    print("$", " ".join(cmd), flush=True)
    r = subprocess.run(cmd, cwd=REPO, capture_output=True, text=True)
    if r.stderr:
        sys.stderr.write(r.stderr)
    if r.returncode != 0:
        raise SystemExit(f"falhou ({r.returncode}): {' '.join(cmd)}")
    linhas = [l for l in r.stdout.splitlines() if l.strip()]
    return linhas[0] if linhas else ""


def dados_de_dataset(cfg, exp: dict) -> None:
    """Datasets reais: os pcaps já baixados e os rótulos convertidos da agenda (D58)."""
    for pcap in (REPO / exp["calibracao_pcap"], REPO / cfg.entrada.pcap):
        if not pcap.exists():
            raise SystemExit(f"pcap ausente: {pcap.relative_to(REPO)} (baixe o dataset; ver DECISIONS.md, D60)")
        print(f"[dados] {pcap.relative_to(REPO)}", flush=True)
    cmd = TCPMON + ["agenda", "--entrada", exp["agenda"], "--saida", cfg.entrada.rotulos, "--estrito"]
    if exp.get("agenda_dias"):
        cmd += ["--dias", *map(str, exp["agenda_dias"])]
    rodar(cmd)


def gerar_dados(cfg, exp: dict, forcar: bool) -> None:
    if "agenda" in exp:
        dados_de_dataset(cfg, exp)
        return
    pcap_teste = REPO / cfg.entrada.pcap
    pcap_cal = REPO / exp["calibracao_pcap"]
    pares = (
        (pcap_cal, exp["calibracao_cenario"], exp["calibracao_semente"]),
        (pcap_teste, exp["teste_cenario"], cfg.semente),
    )
    for pcap, cenario, semente in pares:
        if pcap.exists() and not forcar:
            print(f"[dados] {pcap.relative_to(REPO)} já existe", flush=True)
            continue
        subprocess.run(
            [sys.executable, str(REPO / "lab" / "generate.py"), "--cenario", cenario, "--semente", str(semente),
             "--saida-dir", str(pcap.parent), "--nome", pcap.stem],
            cwd=REPO,
            check=True,
        )


def experimento(caminho: Path, forcar_geracao: bool) -> dict:
    cfg = load_config(caminho)
    exp = cfg.raw.get("experimento") or {}
    if "calibracao_pcap" not in exp:
        raise SystemExit(f"{caminho}: falta a seção 'experimento.calibracao_pcap'")
    gerar_dados(cfg, exp, forcar_geracao)

    args_cal = TCPMON + ["calibrate", "--config", str(caminho), "--pcap", exp["calibracao_pcap"]]
    # D73: recorte da calibração (ex.: trecho benigno antes do primeiro ataque, D61). Sem essas
    # chaves, a calibração herda entrada.inicio/fim; com elas, o recorte é só o informado.
    if "calibracao_inicio" in exp or "calibracao_fim" in exp:
        args_cal += ["--inicio", str(exp.get("calibracao_inicio") or ""), "--fim", str(exp.get("calibracao_fim") or "")]
    cal = rodar(args_cal)
    execucoes = {}
    for camadas in exp.get("configuracoes", [[1], [1, 2], [1, 2, 3]]):
        rotulo = f"C{max(camadas)}"
        execucoes[rotulo] = rodar(
            TCPMON + ["run", "--config", str(caminho), "--camadas", ",".join(map(str, camadas)), "--calibracao", cal]
        )
    args_eval = TCPMON + ["eval", "--rotulos", cfg.entrada.rotulos, "--quieto"]
    for pasta in execucoes.values():
        args_eval += ["--run", pasta]
    avaliacao = rodar(args_eval)
    # D38: análise de sensibilidade da tolerância de rótulo, com as mesmas execuções.
    sensibilidade = {}
    for tol in cfg.avaliacao.sensibilidade_tolerancia_s:
        destino = Path(avaliacao) / f"tolerancia_{tol:g}s"
        sensibilidade[f"{tol:g}"] = rodar(args_eval + ["--tolerancia", repr(tol), "--saida", str(destino)])
    analitica = None
    if "C3" in execucoes:
        analitica = rodar(
            TCPMON + ["analytic", "--calibracao", str(Path(cal).parent), "--teste", execucoes["C3"]]
        )
    # D76: análise à parte do trecho do episódio em que o ataque aparece na captura.
    recorte = None
    if exp.get("recorte") and "C3" in execucoes:
        rc = exp["recorte"]
        rot_rec = str(Path(cfg.entrada.rotulos).with_name(Path(cfg.entrada.rotulos).stem + "_recorte.csv"))
        rodar(TCPMON + ["recorte", "--rotulos", cfg.entrada.rotulos, "--calibracao", str(Path(cal).parent),
                        "--teste", execucoes["C3"], "--classe", rc["classe"], "--bin", repr(float(rc["bin_s"])),
                        "--saida", rot_rec])
        args_rec = [a for a in args_eval]
        args_rec[args_rec.index("--rotulos") + 1] = rot_rec
        recorte = {
            "rotulos": rot_rec,
            "avaliacao": rodar(args_rec + ["--saida", str(Path(avaliacao) / "recorte_rajada")]),
            "analitica": rodar(TCPMON + ["analytic", "--calibracao", str(Path(cal).parent), "--teste", execucoes["C3"],
                                         "--rotulos", rot_rec, "--saida", str(Path(execucoes["C3"]) / "recorte_rajada")]),
        }
    # D41/D77: Zeek e Suricata sobre os mesmos quadros, avaliados à parte com a C3.
    baselines = None
    ferramentas = exp.get("baselines") or []
    if ferramentas and "C3" in execucoes:
        # D80: cada ferramenta roda `baselines.<f>.repeticoes` vezes; a primeira entra na tabela
        # principal e as demais só na faixa das métricas entre repetições.
        repeticoes = {f: [] for f in ferramentas}
        for f in ferramentas:
            for _ in range(int(cfg.raw["baselines"][f]["repeticoes"])):
                repeticoes[f].append(rodar(TCPMON + ["baseline", "--config", str(caminho), "--ferramenta", f,
                                                     "--referencia", execucoes["C3"]]))
        pastas = {f: r[0] for f, r in repeticoes.items()}
        args_b = TCPMON + ["eval", "--rotulos", cfg.entrada.rotulos, "--quieto", "--run", execucoes["C3"]]
        for pasta in pastas.values():
            args_b += ["--run", pasta]
        baselines = {"execucoes": pastas, "avaliacao": rodar(args_b + ["--saida", str(Path(avaliacao) / "baselines")])}
        conjuntos = [("avaliacao", cfg.entrada.rotulos, Path(avaliacao) / "baselines")]
        if recorte:
            args_br = list(args_b)
            args_br[args_br.index("--rotulos") + 1] = recorte["rotulos"]
            baselines["avaliacao_recorte_rajada"] = rodar(
                args_br + ["--saida", str(Path(avaliacao) / "recorte_rajada" / "baselines")]
            )
            conjuntos.append(("avaliacao_recorte_rajada", recorte["rotulos"],
                              Path(avaliacao) / "recorte_rajada" / "baselines"))
        baselines["repeticoes"] = {}
        for f, pastas_f in repeticoes.items():
            if len(pastas_f) < 2:
                continue
            nome = FERRAMENTAS[f]
            info = {"execucoes": pastas_f}
            for chave, rotulos, destino in conjuntos:
                avals = [destino]
                for i, pasta in enumerate(pastas_f[1:], start=2):
                    avals.append(Path(rodar(TCPMON + ["eval", "--rotulos", rotulos, "--quieto", "--run", execucoes["C3"],
                                                      "--run", pasta, "--saida", str(destino / "repeticoes" / f"{f}_{i}")])))
                tabela = destino / f"faixa_repeticoes_{f}.csv"
                faixa(avals, nome).to_csv(tabela, index=False)
                info[chave] = str(tabela)
            baselines["repeticoes"][f] = info
    resumo = {
        "config": str(caminho),
        "quando": datetime.now().isoformat(timespec="seconds"),
        "calibracao": cal,
        "execucoes": execucoes,
        "avaliacao": avaliacao,
        "sensibilidade_tolerancia": sensibilidade,
        "analitica": analitica,
        "recorte_rajada": recorte,
        "baselines": baselines,
    }
    saida = REPO / cfg.saida
    saida.mkdir(parents=True, exist_ok=True)
    (saida / "experimento.json").write_text(json.dumps(resumo, indent=2, ensure_ascii=False))
    print(f"[ok] {caminho.name}: {avaliacao}", flush=True)
    return resumo


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Reproduz os experimentos do zero.")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--todos", action="store_true", help="todas as configurações em configs/experiments/")
    g.add_argument("--config", action="append", help="uma configuração de experimento (repita para várias)")
    ap.add_argument("--gerar", action="store_true", help="regenera os pcaps do laboratório mesmo se existirem")
    a = ap.parse_args(argv)
    configs = (
        sorted((REPO / "configs" / "experiments").glob("*.yaml")) if a.todos else [Path(c).resolve() for c in a.config]
    )
    for c in configs:
        experimento(c, a.gerar)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
