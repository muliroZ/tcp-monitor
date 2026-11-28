"""Rotulagem e pontuação de janelas; avaliação ponta a ponta numa fixture."""

import json

import numpy as np
import pandas as pd
from conftest import FIXTURES, REPO

from tcpmon.alerts import Alerta
from tcpmon.cli import main
from tcpmon.eval.windows import (
    alertas_por_janela,
    com_alerta,
    detectadas,
    janelas_antes,
    janelas_depois,
    latencia_episodio,
    rotular,
)
from tcpmon.io.labels import Episodio


def alerta(janela, cliente="", servidor="", t_alerta=None, motivo="X"):
    return Alerta(1, motivo, "", cliente, servidor, float(janela), float(janela if t_alerta is None else t_alerta), janela)


EPS = [
    Episodio("e1", "xmas", 10.5, 13.2, "origem", "10.0.0.66"),
    Episodio("e2", "synflood", 30.0, 30.0, "servidor", "10.0.0.10"),  # pontual
]


def test_positivas_transicao_benignas():
    r = rotular(EPS, t0=0.0, w=1.0, n=100, tau=5.0)
    assert list(np.flatnonzero(r.positivas["xmas"])) == [10, 11, 12, 13]
    assert list(np.flatnonzero(r.positivas["synflood"])) == [30]
    # Transição: janelas que intersectam [t_fim, t_fim + τ] e não são positivas.
    assert list(np.flatnonzero(r.transicao)) == [14, 15, 16, 17, 18, 31, 32, 33, 34, 35]
    assert not r.benigna[10] and not r.benigna[14] and r.benigna[19] and r.benigna[9]
    assert r.benigna.sum() == 100 - 4 - 1 - 10


def test_tolerancia_zero_nao_cria_zona():
    r0 = rotular(EPS, t0=0.0, w=1.0, n=100, tau=5.0)
    r = rotular(EPS, t0=0.0, w=1.0, n=100, tau=5.0, tolerancia=0.0)
    assert not r.tolerancia.any()
    assert (r.benigna == r0.benigna).all() and (r.transicao == r0.transicao).all()


def test_tolerancia_menor_que_tau():
    """D38: [t_inicio − tol, t_inicio) e (t_fim, t_fim + tol] saem das benignas."""
    r = rotular(EPS, t0=0.0, w=1.0, n=100, tau=5.0, tolerancia=3.0)
    # Depois do fim, a tolerância (3 s) cai dentro da transição (5 s): nada novo.
    assert list(np.flatnonzero(r.tolerancia)) == [7, 8, 9, 27, 28, 29]
    assert list(np.flatnonzero(r.positivas["xmas"])) == [10, 11, 12, 13]  # positivas não mudam
    assert list(np.flatnonzero(r.transicao)) == [14, 15, 16, 17, 18, 31, 32, 33, 34, 35]
    assert not (r.tolerancia & r.benigna).any() and not (r.tolerancia & r.transicao).any()
    assert r.benigna.sum() == 100 - 5 - 10 - 6


def test_tolerancia_maior_que_tau():
    r = rotular(EPS, t0=0.0, w=1.0, n=100, tau=5.0, tolerancia=8.0)
    esperado = [*range(2, 10), 19, 20, 21, *range(22, 30), 36, 37, 38]
    assert list(np.flatnonzero(r.tolerancia)) == esperado
    assert r.benigna.sum() == 100 - 5 - 10 - len(esperado)


def test_classes_fora_da_conta():
    """D64: episódios dessas classes não são positivos; suas janelas também não são benignas."""
    eps = [*EPS, Episodio("e3", "portscan_firewall_ligado", 50.0, 52.5, "origem", "10.0.0.66")]
    r0 = rotular(EPS, t0=0.0, w=1.0, n=100, tau=5.0)
    r = rotular(eps, t0=0.0, w=1.0, n=100, tau=5.0, fora_da_conta={"portscan_firewall_ligado"})
    assert "portscan_firewall_ligado" not in r.positivas and [e.episodio for e in r.episodios] == ["e1", "e2"]
    assert [e.episodio for e in r.episodios_fora_da_conta] == ["e3"]
    assert list(np.flatnonzero(r.fora_da_conta)) == [50, 51, 52]
    assert list(np.flatnonzero(r.transicao)) == [*np.flatnonzero(r0.transicao), 53, 54, 55, 56, 57]
    assert not (r.fora_da_conta & (r.benigna | r.transicao | r.tolerancia)).any()
    assert r.benigna.sum() == r0.benigna.sum() - 3 - 5
    # Uma janela positiva de outro episódio continua positiva.
    eps2 = [*EPS, Episodio("e4", "portscan_firewall_ligado", 11.0, 12.0, "origem", "10.0.0.66")]
    r2 = rotular(eps2, t0=0.0, w=1.0, n=100, tau=5.0, fora_da_conta={"portscan_firewall_ligado"})
    assert not r2.fora_da_conta[11] and r2.positivas["xmas"][11]


def test_janelas_de_tolerancia_nas_bordas():
    # [8, 10): a janela 10 começa em 10 e fica fora; (13, 15]: a janela 15 contém 15.
    assert list(janelas_antes(10.0, 2.0, 0.0, 1.0, 100)) == [8, 9]
    assert list(janelas_depois(13.0, 2.0, 0.0, 1.0, 100)) == [13, 14, 15]
    assert list(janelas_antes(1.0, 5.0, 0.0, 1.0, 100)) == [0]  # corta no início da captura
    assert list(janelas_depois(98.5, 5.0, 0.0, 1.0, 100)) == [98, 99]  # e no fim


def test_deteccao_exige_chave_e_janela():
    r = rotular(EPS, t0=0.0, w=1.0, n=100, tau=5.0)
    alertas = [
        alerta(10, cliente="10.0.0.66:4000"),  # casa
        alerta(11, cliente="10.0.0.99:4000"),  # outra origem: benigno durante o episódio
        alerta(12, servidor="10.0.0.66:80"),  # IP certo no campo errado
        alerta(30, servidor="10.0.0.10"),  # agregador: IP sem porta
        alerta(50, cliente="1.2.3.4:1"),  # falso alarme
        alerta(15, cliente="10.0.0.66:1"),  # transição: não é detecção nem falso alarme
    ]
    pj = alertas_por_janela(alertas)
    assert list(np.flatnonzero(detectadas(r, pj, "xmas"))) == [10]
    assert list(np.flatnonzero(detectadas(r, pj, "synflood"))) == [30]
    fa = com_alerta(r, pj) & r.benigna
    assert list(np.flatnonzero(fa)) == [50]


def test_latencia():
    r = rotular(EPS, t0=0.0, w=1.0, n=100, tau=5.0)
    pj = alertas_por_janela([alerta(11, cliente="10.0.0.66:1", t_alerta=11.7), alerta(12, cliente="10.0.0.66:2", t_alerta=11.9)])
    assert latencia_episodio(r, EPS[0], pj) == 11.7 - 10.5
    assert latencia_episodio(r, EPS[1], pj) is None


def test_eval_ponta_a_ponta(tmp_path):
    pcap = FIXTURES / "fixture_temporal_s42.pcap"
    rot = FIXTURES / "fixture_temporal_s42_labels.csv"
    cfg = tmp_path / "cfg.yaml"
    cfg.write_text(f"base: {REPO / 'configs' / 'experiments' / 'lab.yaml'}\nsaida: {tmp_path / 'res'}\n")
    cal = tmp_path / "cal.json"
    cal.write_text(json.dumps({"k": {"10.77.0.10": 3}, "k_scan": 1, "servidores": ["10.77.0.10"]}))  # valores arbitrários: o teste não depende deles
    pastas = []
    for camadas in ("1", "1,2", "1,2,3"):
        assert main(["run", "--config", str(cfg), "--pcap", str(pcap), "--camadas", camadas, "--calibracao", str(cal)]) == 0
    pastas = sorted(p for p in (tmp_path / "res").iterdir())
    saida = tmp_path / "eval"
    args = ["eval", "--rotulos", str(rot), "--saida", str(saida), "--quieto"]
    for p in pastas:
        args += ["--run", str(p)]
    assert main(args) == 0
    for arq in ("metricas.csv", "episodios.csv", "mcnemar.csv", "falsos_alarmes.csv", "transicao.csv", "desempenho.csv", "inclusao.json", "resumo.md", "pfa_por_servidor.csv"):
        assert (saida / arq).is_file()
    m = pd.read_csv(saida / "metricas.csv")
    assert set(m["config"]) == {"C1", "C2", "C3"}
    assert set(m["classe"]) == {"handshake_incompleto", "synflood_alta"}
    # Comportamento determinístico: C1 não tem nenhum alerta temporal que case.
    assert (m.loc[m["config"] == "C1", "TP"] == 0).all()
    t = pd.read_csv(saida / "mcnemar.csv")
    assert len(t) == 6 and (t["p_holm"] >= t["p_valor"]).all()
    pf = pd.read_csv(saida / "pfa_por_servidor.csv")
    assert set(pf["servidor"]) == {"10.77.0.10"} and set(pf["config"]) == {"C1", "C2", "C3"}
    inc = json.loads((saida / "inclusao.json").read_text())
    assert inc["C1_em_C2"]["violacoes"] == 0 and inc["C2_em_C3"]["violacoes"] == 0
    av = json.loads((saida / "avaliacao.json").read_text())
    assert av["tolerancia_rotulo_s"] == 0.0 and av["janelas_tolerancia"] == 0  # lab.yaml: rótulos exatos
    # D38: --tolerancia sobrescreve a da configuração; mesmas execuções, outra rotulagem.
    saida60 = tmp_path / "eval60"
    assert main(args[:4] + [str(saida60)] + args[5:] + ["--tolerancia", "60"]) == 0
    av60 = json.loads((saida60 / "avaliacao.json").read_text())
    assert av60["tolerancia_rotulo_s"] == 60.0 and av60["janelas_tolerancia"] > 0
    assert av60["janelas_benignas"] + av60["janelas_tolerancia"] <= av["janelas_benignas"]


def test_resumo_lido_em_fluxo_igual_ao_da_lista(tmp_path):
    """D78: o resumo por janela lido do alerts.csv em fluxo é o mesmo da lista de alertas."""
    from tcpmon.alerts import iter_campos_avaliacao, write_alerts
    from tcpmon.eval.windows import resumir_por_janela

    alertas = [
        alerta(3, cliente="10.0.0.66:1", servidor="10.0.0.10:80", t_alerta=3.9),
        alerta(3, cliente="10.0.0.66:2", servidor="10.0.0.10:80", t_alerta=3.2, motivo="Y"),
        alerta(4, servidor="10.0.0.10", t_alerta=4.5, motivo="AGG_HANDSHAKE_PENDENTE"),
        alerta(7, cliente="[2001:db8::1]:5", t_alerta=7.1),
        alerta(-1, cliente="1.2.3.4:1", t_alerta=-0.5),
    ]
    write_alerts(tmp_path / "alerts.csv", "r", alertas)
    lido = resumir_por_janela(iter_campos_avaliacao(tmp_path / "alerts.csv"))
    lista = alertas_por_janela(alertas)
    assert lido.keys() == lista.keys()
    for i in lido:
        a, b = lido[i], lista[i]
        assert (a.n, a.motivos, a.t_min, a.servidores_agregador) == (b.n, b.motivos, b.t_min, b.servidores_agregador)
    assert lido[3].n == 2 and lido[3].t_min[("origem", "10.0.0.66")] == 3.2
    assert lido[4].servidores_agregador == {"10.0.0.10"} and lido[7].servidores() == set()
