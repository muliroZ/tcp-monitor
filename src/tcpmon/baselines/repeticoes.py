"""Faixa das métricas entre repetições de um baseline (D80).

O Suricata não repete a saída byte a byte entre execuções sobre o mesmo pcap: a thread que
encerra fluxos por tempo esgotado acorda pelo relógio da máquina. O experimento roda o baseline
``repeticoes`` vezes, avalia cada execução com a C3 e reporta o mínimo e o máximo por classe.
A tabela principal continua sendo a da primeira execução.
"""

from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path

import pandas as pd

COLUNAS = ("TP", "FN", "FP", "TN", "P_D", "P_FA")


def faixa(avaliacoes: Iterable[str | Path], config: str) -> pd.DataFrame:
    """Mínimo e máximo, por classe, das métricas de ``config`` nas avaliações dadas."""
    tabelas = []
    for i, pasta in enumerate(avaliacoes, start=1):
        # Só o vazio é ausente: "null" é nome de classe (D62), não valor faltante.
        m = pd.read_csv(Path(pasta) / "metricas.csv", keep_default_na=False, na_values=[""])
        m = m[m["config"] == config]
        if m.empty:
            raise ValueError(f"{pasta}: sem métricas da configuração {config}")
        tabelas.append(m.assign(repeticao=i))
    todas = pd.concat(tabelas, ignore_index=True)
    g = todas.groupby("classe", sort=True)
    out = pd.DataFrame({"config": config, "repeticoes": g["repeticao"].nunique()})
    for c in COLUNAS:
        out[f"{c}_min"] = g[c].min()
        out[f"{c}_max"] = g[c].max()
    return out.reset_index()
