"""Conversão dos logs do Zeek e do Suricata para o esquema de ``alerts.csv`` (D41, D77).

Funções puras: recebem os logs já gravados e a grade de janelas da execução de referência
do tcpmon sobre o mesmo pcap, e devolvem :class:`tcpmon.alerts.Alerta`. Os alertas dos
baselines têm ``camada = 0``; a avaliação casa alertas por chave, não por motivo.
"""

from __future__ import annotations

import json
import math
from collections import Counter
from collections.abc import Iterable, Iterator
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from tcpmon.alerts import Alerta
from tcpmon.flows.key import format_endpoint

CAMADA_BASELINE = 0


@dataclass(frozen=True)
class Grade:
    """Grade de janelas da execução de referência (t0 e W)."""

    t0: float
    janela_s: float

    def janela(self, t: float) -> int:
        return math.floor((t - self.t0) / self.janela_s)


def _endpoint(ip: str | None, porta) -> str:
    if not ip:
        return ""
    if porta is None or porta == "":
        return ip
    return format_endpoint((ip, int(porta)))


def _linhas_json(caminho: Path) -> Iterator[dict]:
    if not caminho.exists():
        return
    with caminho.open(encoding="utf-8") as fh:
        for linha in fh:
            linha = linha.strip()
            if linha and not linha.startswith("#"):
                yield json.loads(linha)


def _alerta_zeek(reg: dict, motivo: str, grade: Grade, detalhe: dict) -> Alerta:
    ts = float(reg["ts"])
    t_alerta = float(reg.get("_write_ts", ts))
    cliente = _endpoint(reg.get("id.orig_h") or reg.get("src"), reg.get("id.orig_p"))
    servidor = _endpoint(reg.get("id.resp_h") or reg.get("dst"), reg.get("id.resp_p") or reg.get("p"))
    return Alerta(
        camada=CAMADA_BASELINE,
        motivo=motivo,
        fluxo=reg.get("uid") or "",
        cliente=cliente,
        servidor=servidor,
        t_evidencia=ts,
        t_alerta=t_alerta,
        janela=grade.janela(ts),
        detalhe={k: v for k, v in detalhe.items() if v not in (None, "")},
    )


def alertas_zeek(
    pasta_logs: str | Path,
    estados_conn: Iterable[str],
    weird_artefatos: Iterable[str],
    grade: Grade,
    protocolos_conn: Iterable[str],
) -> tuple[list[Alerta], dict]:
    """Alertas do ``conn.log``, ``weird.log`` e ``notice.log`` (JSON) e contagens da conversão.

    Do ``conn.log`` só entram conexões dos ``protocolos_conn`` (os estados descrevem o
    handshake TCP); as contagens de ``conn_state`` são por protocolo.
    """
    pasta = Path(pasta_logs)
    estados = set(estados_conn)
    protocolos = set(protocolos_conn)
    artefatos = set(weird_artefatos)
    alertas: list[Alerta] = []
    cont: dict[str, Counter] = {"conn_state": Counter(), "weird_convertidos": Counter(), "weird_artefatos": Counter()}

    for reg in _linhas_json(pasta / "conn.log"):
        estado = reg.get("conn_state", "")
        proto = reg.get("proto", "")
        cont["conn_state"][f"{proto}:{estado}"] += 1
        if estado in estados and proto in protocolos:
            alertas.append(
                _alerta_zeek(
                    reg,
                    f"ZEEK_CONN_{estado}",
                    grade,
                    {"ferramenta": "zeek", "log": "conn", "conn_state": estado, "history": reg.get("history"),
                     "proto": reg.get("proto"), "service": reg.get("service")},
                )
            )
    for reg in _linhas_json(pasta / "weird.log"):
        nome = reg.get("name", "")
        if nome in artefatos:
            cont["weird_artefatos"][nome] += 1
            continue
        cont["weird_convertidos"][nome] += 1
        alertas.append(
            _alerta_zeek(reg, f"ZEEK_WEIRD_{nome}", grade,
                         {"ferramenta": "zeek", "log": "weird", "nome": nome, "addl": reg.get("addl"),
                          "fonte": reg.get("source")})
        )
    notices = Counter()
    for reg in _linhas_json(pasta / "notice.log"):
        nota = str(reg.get("note", ""))
        notices[nota] += 1
        alertas.append(
            _alerta_zeek(reg, f"ZEEK_NOTICE_{nota}", grade,
                         {"ferramenta": "zeek", "log": "notice", "nota": nota, "msg": reg.get("msg")})
        )
    cont["notice"] = notices
    alertas.sort(key=lambda a: (a.t_evidencia, a.t_alerta, a.motivo, a.fluxo))
    return alertas, {k: dict(sorted(v.items())) for k, v in cont.items()}


def _ts_suricata(texto: str) -> float:
    return datetime.strptime(texto, "%Y-%m-%dT%H:%M:%S.%f%z").timestamp()


def alertas_suricata(eve: str | Path, sids_artefatos: Iterable[int], grade: Grade) -> tuple[list[Alerta], dict]:
    """Alertas do ``eve.json`` (``event_type = alert``) e contagens da conversão."""
    artefatos = {int(s) for s in sids_artefatos}
    alertas: list[Alerta] = []
    convertidos, excluidos = Counter(), Counter()
    for ev in _linhas_json(Path(eve)):
        if ev.get("event_type") != "alert":
            continue
        al = ev["alert"]
        sid = int(al["signature_id"])
        rotulo = f"{sid} {al.get('signature', '')}"
        if sid in artefatos:
            excluidos[rotulo] += 1
            continue
        convertidos[rotulo] += 1
        src = _endpoint(ev.get("src_ip"), ev.get("src_port"))
        dst = _endpoint(ev.get("dest_ip"), ev.get("dest_port"))
        # Cliente = quem abriu o fluxo: num pacote do servidor para o cliente, src é o servidor.
        cliente, servidor = (dst, src) if ev.get("direction") == "to_client" else (src, dst)
        ts = _ts_suricata(ev["timestamp"])
        alertas.append(
            Alerta(
                camada=CAMADA_BASELINE,
                motivo=f"SURICATA_{sid}",
                fluxo=str(ev.get("flow_id", "")),
                cliente=cliente,
                servidor=servidor,
                t_evidencia=ts,
                t_alerta=ts,
                janela=grade.janela(ts),
                detalhe={k: v for k, v in {
                    "ferramenta": "suricata", "assinatura": al.get("signature"), "categoria": al.get("category"),
                    "rev": al.get("rev"), "proto": ev.get("proto"), "direcao": ev.get("direction"),
                }.items() if v not in (None, "")},
            )
        )
    alertas.sort(key=lambda a: (a.t_evidencia, a.t_alerta, a.motivo, a.fluxo))
    return alertas, {"convertidos": dict(sorted(convertidos.items())), "artefatos_excluidos": dict(sorted(excluidos.items()))}
