"""Baselines Zeek e Suricata (D41, D77): conversão dos logs e preparação da entrada.

Logs sintéticos no formato JSON das ferramentas; endereços de documentação (192.0.2.0/24).
A execução em container não é testada aqui (depende do Docker e das imagens).
"""

import json

import pytest
from pcaputil import CLI, FLAGS, SRV, P, write_pcap, write_pcapng

from tcpmon.alerts import read_alerts, write_alerts
from tcpmon.baselines.conversao import CAMADA_BASELINE, Grade, alertas_suricata, alertas_zeek
from tcpmon.baselines.execucao import BaselineError, _yaml_texto, preparar_entrada
from tcpmon.cli import build_parser
from tcpmon.eval.windows import casa
from tcpmon.io.pcap_reader import ReadCounters, read_captura, read_packets, sha256_captura

ESTADOS = ["S0", "REJ", "RSTOS0", "RSTRH", "SH", "SHR", "OTH"]
ARTEFATOS_ZEEK = ["truncated_tcp_payload", "bad_TCP_checksum"]
GRADE = Grade(t0=1000.0, janela_s=1.0)


def jsonl(caminho, registros):
    caminho.write_text("".join(json.dumps(r) + "\n" for r in registros), encoding="utf-8")


def conn(uid, estado, ts, proto="tcp", orig=("192.0.2.1", 40000), resp=("192.0.2.10", 80), write_ts=None):
    r = {"ts": ts, "uid": uid, "id.orig_h": orig[0], "id.orig_p": orig[1], "id.resp_h": resp[0],
         "id.resp_p": resp[1], "proto": proto, "conn_state": estado, "history": "S"}
    if write_ts is not None:
        r["_write_ts"] = write_ts
    return r


def test_zeek_conn_estados_protocolo_e_tempos(tmp_path):
    jsonl(tmp_path / "conn.log", [
        conn("C1", "S0", 1000.5, write_ts=1065.0),
        conn("C2", "SF", 1001.0, write_ts=1002.0),
        conn("C3", "S0", 1002.2, proto="udp", write_ts=1003.0),  # UDP não entra (D77)
        conn("C4", "REJ", 1003.9, orig=("2001:db8::1", 5), resp=("2001:db8::2", 22), write_ts=1004.0),
        conn("C5", "S1", 1004.0, write_ts=1005.0),
    ])
    alertas, cont = alertas_zeek(tmp_path, ESTADOS, ARTEFATOS_ZEEK, GRADE, ["tcp"])
    assert [a.motivo for a in alertas] == ["ZEEK_CONN_S0", "ZEEK_CONN_REJ"]
    a, b = alertas
    assert a.camada == CAMADA_BASELINE
    assert (a.t_evidencia, a.t_alerta, a.janela) == (1000.5, 1065.0, 0)  # janela de ts; alerta na escrita
    assert (a.cliente, a.servidor, a.fluxo) == ("192.0.2.1:40000", "192.0.2.10:80", "C1")
    assert (b.cliente, b.servidor, b.janela) == ("[2001:db8::1]:5", "[2001:db8::2]:22", 3)
    assert cont["conn_state"] == {"tcp:REJ": 1, "tcp:S0": 1, "tcp:S1": 1, "tcp:SF": 1, "udp:S0": 1}
    assert casa(a, "origem", "192.0.2.1") and casa(a, "servidor", "192.0.2.10")


def test_zeek_weird_artefatos_e_notice(tmp_path):
    jsonl(tmp_path / "weird.log", [
        {"ts": 1001.0, "uid": "C1", "id.orig_h": "192.0.2.1", "id.orig_p": 1, "id.resp_h": "192.0.2.10",
         "id.resp_p": 80, "name": "truncated_tcp_payload", "_write_ts": 1001.0},
        {"ts": 1002.0, "uid": "C2", "id.orig_h": "192.0.2.1", "id.orig_p": 1, "id.resp_h": "192.0.2.10",
         "id.resp_p": 80, "name": "SYN_with_data", "_write_ts": 1002.0},
        {"ts": 1003.0, "name": "truncated_header_sem_conexao", "_write_ts": 1003.0},
    ])
    jsonl(tmp_path / "notice.log", [{"ts": 1004.5, "note": "Teste::Nota", "msg": "m", "src": "192.0.2.7",
                                    "dst": "192.0.2.10", "p": 443, "_write_ts": 1004.6}])
    alertas, cont = alertas_zeek(tmp_path, ESTADOS, ARTEFATOS_ZEEK, GRADE, ["tcp"])
    motivos = [a.motivo for a in alertas]
    assert motivos == ["ZEEK_WEIRD_SYN_with_data", "ZEEK_WEIRD_truncated_header_sem_conexao", "ZEEK_NOTICE_Teste::Nota"]
    assert cont["weird_artefatos"] == {"truncated_tcp_payload": 1}
    sem_conexao = alertas[1]
    assert sem_conexao.cliente == "" and sem_conexao.servidor == ""  # conta para P_FA, não casa chave
    nota = alertas[2]
    assert (nota.cliente, nota.servidor, nota.t_alerta) == ("192.0.2.7", "192.0.2.10:443", 1004.6)


def test_zeek_sem_logs(tmp_path):
    alertas, cont = alertas_zeek(tmp_path, ESTADOS, ARTEFATOS_ZEEK, GRADE, ["tcp"])
    assert alertas == [] and cont["conn_state"] == {}


def eve_alerta(sid, ts, src, dst, direcao="to_server", **extra):
    return {"timestamp": ts, "event_type": "alert", "flow_id": 7, "src_ip": src[0], "src_port": src[1],
            "dest_ip": dst[0], "dest_port": dst[1], "proto": "TCP", "direction": direcao,
            "alert": {"signature_id": sid, "signature": f"assinatura {sid}", "category": "c", "rev": 1}, **extra}


def test_suricata_direcao_artefatos_e_tempo(tmp_path):
    eve = tmp_path / "eve.json"
    jsonl(eve, [
        eve_alerta(1, "1970-01-01T00:16:40.250000+0000", ("192.0.2.1", 40000), ("192.0.2.10", 80)),
        # Pacote do servidor para o cliente: o cliente do alerta continua sendo quem abriu o fluxo.
        eve_alerta(2, "1970-01-01T00:16:41.500000+0000", ("192.0.2.10", 80), ("192.0.2.1", 40000), "to_client"),
        eve_alerta(2200074, "1970-01-01T00:16:42.000000+0000", ("192.0.2.1", 1), ("192.0.2.10", 80)),
        {"timestamp": "1970-01-01T00:16:43.000000+0000", "event_type": "flow"},
        # Horário com deslocamento de fuso: o instante é o mesmo.
        eve_alerta(3, "1969-12-31T21:16:44.000000-0300", ("192.0.2.1", 1), ("192.0.2.10", 80)),
    ])
    alertas, cont = alertas_suricata(eve, [2200074], GRADE)
    assert [a.motivo for a in alertas] == ["SURICATA_1", "SURICATA_2", "SURICATA_3"]
    a1, a2, a3 = alertas
    assert (a1.t_evidencia, a1.t_alerta, a1.janela) == (1000.25, 1000.25, 0)
    assert (a2.cliente, a2.servidor) == ("192.0.2.1:40000", "192.0.2.10:80")
    assert a3.t_evidencia == 1004.0 and a3.janela == 4
    assert cont["artefatos_excluidos"] == {"2200074 assinatura 2200074": 1}
    assert a2.detalhe["direcao"] == "to_client" and a2.camada == CAMADA_BASELINE


def test_alertas_dos_baselines_no_esquema(tmp_path):
    jsonl(tmp_path / "conn.log", [conn("C1", "OTH", 1000.5, write_ts=1001.0)])
    alertas, _ = alertas_zeek(tmp_path, ESTADOS, [], GRADE, ["tcp"])
    write_alerts(tmp_path / "alerts.csv", "r", alertas)
    assert read_alerts(tmp_path / "alerts.csv") == alertas


# ---------------------------------------------------------------- entrada


def ref_de(caminho, inicio=None, fim=None):
    return {"pcap": {"caminho": str(caminho), **sha256_captura(caminho), "inicio": inicio, "fim": fim}}


def test_entrada_arquivo_unico_sem_recorte_vai_direto(tmp_path):
    pcap = tmp_path / "a.pcap"
    write_pcap(pcap, [P(0.0, CLI, SRV, FLAGS["SYN"])])
    caminho, info = preparar_entrada(ref_de(pcap), tmp_path / "prep", None)
    assert caminho == pcap and info["preparado"] is False
    assert not (tmp_path / "prep").exists()


def test_entrada_preparada_tem_os_mesmos_quadros_do_tcpmon(tmp_path):
    d = tmp_path / "captura"
    d.mkdir()
    write_pcap(d / "x_0", [P(0.0, CLI, SRV, FLAGS["SYN"]), P(1.0, SRV, CLI, FLAGS["SYNACK"])])
    write_pcapng(d / "x_01", [P(2.0, CLI, SRV, FLAGS["ACK"]), P(1.5, CLI, SRV, FLAGS["PSHACK"])])
    write_pcap(d / "x_02", [P(3.0, CLI, SRV, FLAGS["FIN"]), P(9.0, CLI, SRV, FLAGS["RST"])])
    ref = ref_de(d, inicio=0.5, fim=5.0)
    c_ref = ReadCounters()
    esperado = list(read_captura(d, c_ref, 0.5, 5.0))
    caminho, info = preparar_entrada(ref, tmp_path / "prep", {"pacotes_lidos": c_ref.lidos})
    assert info["preparado"] and info["quadros"] == c_ref.lidos == 4
    obtido = list(read_packets(caminho))
    assert [(p.ts, p.flags) for p in obtido] == [(p.ts, p.flags) for p in esperado]  # ordem do arquivo, sem reordenar
    # Segunda chamada reaproveita o pcap preparado (sidecar confere).
    mtime = caminho.stat().st_mtime_ns
    caminho2, info2 = preparar_entrada(ref, tmp_path / "prep", {"pacotes_lidos": 4})
    assert caminho2 == caminho and caminho.stat().st_mtime_ns == mtime and info2["sha256"] == info["sha256"]


def test_entrada_preparada_confere_contagem_da_referencia(tmp_path):
    d = tmp_path / "captura"
    d.mkdir()
    write_pcap(d / "x_0", [P(0.0, CLI, SRV, FLAGS["SYN"])])
    write_pcap(d / "x_1", [P(1.0, SRV, CLI, FLAGS["SYNACK"])])
    with pytest.raises(BaselineError, match="o tcpmon leu 5"):
        preparar_entrada(ref_de(d), tmp_path / "prep", {"pacotes_lidos": 5})


def test_yaml_texto_preserva_escalares():
    import yaml

    texto = "a: yes\nb: no\nc:\nd: '0644'\ne: [1.0, x]\n"
    conf = yaml.load(texto, Loader=yaml.BaseLoader)
    volta = yaml.load(_yaml_texto(conf), Loader=yaml.BaseLoader)
    assert volta == conf
    assert yaml.safe_load(_yaml_texto(conf))["c"] is None  # nó vazio continua vazio
    assert "yes" in _yaml_texto(conf) and "true" not in _yaml_texto(conf)


def test_cli_baseline_argumentos():
    a = build_parser().parse_args(["baseline", "--config", "c.yaml", "--ferramenta", "zeek", "--referencia", "r"])
    assert (a.ferramenta, a.referencia) == ("zeek", "r")
    with pytest.raises(SystemExit):
        build_parser().parse_args(["baseline", "--config", "c.yaml", "--ferramenta", "snort", "--referencia", "r"])


def test_faixa_entre_repeticoes(tmp_path):
    from tcpmon.baselines.repeticoes import faixa

    pastas = []
    for i, (tp, fp) in enumerate([(10, 3), (12, 2), (11, 3)]):
        d = tmp_path / f"e{i}"
        d.mkdir()
        linhas = [{"config": "Suricata", "classe": "c", "TP": tp, "FN": 20 - tp, "FP": fp, "TN": 50 - fp,
                   "P_D": tp / 20, "P_FA": fp / 50},
                  {"config": "Suricata", "classe": "null", "TP": 0, "FN": 5, "FP": fp, "TN": 50 - fp,
                   "P_D": 0.0, "P_FA": fp / 50},
                  {"config": "C3", "classe": "c", "TP": 1, "FN": 19, "FP": 0, "TN": 50, "P_D": 0.05, "P_FA": 0.0}]
        import pandas as pd

        pd.DataFrame(linhas).to_csv(d / "metricas.csv", index=False)
        pastas.append(d)
    f = faixa(pastas, "Suricata")
    r, nulo = f.to_dict("records")
    assert nulo["classe"] == "null"
    assert r["repeticoes"] == 3 and (r["TP_min"], r["TP_max"]) == (10, 12) and (r["FP_min"], r["FP_max"]) == (2, 3)
    assert (r["P_D_min"], r["P_D_max"]) == (0.5, 0.6)
    with pytest.raises(ValueError, match="Zeek"):
        faixa(pastas, "Zeek")
