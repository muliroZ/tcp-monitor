# Apêndice: tabelas completas dos experimentos

Copiadas sem edição dos `resumo.md` gerados por `tcpmon eval` nas execuções de 2026-11-28
(`python experiments/run.py --todos`). Síntese e interpretação em
[resultados_alcancados.md](resultados_alcancados.md).

## Laboratório, W = 1 s

Pasta: `results/lab/eval-20261128-131728`

### C1, C2 e C3


- Janela W = 1.0 s; τ_hs = 63.0 s; 9228 janelas completas (1384 benignas, 4473 de transição, 0 de tolerância de rótulo, 0 fora da conta).
- Tolerância de rótulo (D38): ±0 s.
- Rótulos: `data/lab/teste_s42_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C1 | C2 | C3 |
| --- | --- | --- | --- |
| ack_sem_syn | 1.000 [0.987, 1.000] (301/301) | 1.000 [0.987, 1.000] (301/301) | 1.000 [0.987, 1.000] (301/301) |
| handshake_incompleto | 0.000 [0.000, 0.060] (0/60) | 1.000 [0.940, 1.000] (60/60) | 1.000 [0.940, 1.000] (60/60) |
| null | 1.000 [0.987, 1.000] (301/301) | 1.000 [0.987, 1.000] (301/301) | 1.000 [0.987, 1.000] (301/301) |
| synflood_alta | 0.000 [0.000, 0.004] (0/903) | 0.898 [0.877, 0.916] (811/903) | 0.999 [0.994, 1.000] (902/903) |
| synflood_baixa | 0.000 [0.000, 0.003] (0/1204) | 0.135 [0.117, 0.156] (163/1204) | 0.597 [0.569, 0.625] (719/1204) |
| varredura_horizontal | 0.000 [0.000, 0.013] (0/301) | 0.000 [0.000, 0.013] (0/301) | 0.997 [0.981, 0.999] (300/301) |
| xmas | 1.000 [0.987, 1.000] (301/301) | 1.000 [0.987, 1.000] (301/301) | 1.000 [0.987, 1.000] (301/301) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C1 | 0.0000 [0.0000, 0.0028] | 0/1384 |
| C2 | 0.0000 [0.0000, 0.0028] | 0/1384 |
| C3 | 0.0022 [0.0007, 0.0064] | 3/1384 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C1 | 10.77.0.10 | 0.0000 [0.0000, 0.0028] | 0.0000 [0.0000, 0.0028] |
| C2 | 10.77.0.10 | 0.0000 [0.0000, 0.0028] | 0.0000 [0.0000, 0.0028] |
| C3 | 10.77.0.10 | 0.0022 [0.0007, 0.0064] | 0.0022 [0.0007, 0.0064] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | ack_sem_syn | 1.000 | 1.000 | 0.03 | 0.03 | 1/1 |
| C1 | handshake_incompleto | — | — | — | — | 0/60 |
| C1 | null | 1.000 | 1.000 | 0.02 | 0.02 | 1/1 |
| C1 | synflood_alta | — | — | — | — | 0/3 |
| C1 | synflood_baixa | — | — | — | — | 0/4 |
| C1 | varredura_horizontal | — | — | — | — | 0/1 |
| C1 | xmas | 1.000 | 1.000 | 0.03 | 0.03 | 1/1 |
| C2 | ack_sem_syn | 1.000 | 1.000 | 0.03 | 0.03 | 1/1 |
| C2 | handshake_incompleto | 1.000 | 1.000 | 63.00 | 63.00 | 60/60 |
| C2 | null | 1.000 | 1.000 | 0.02 | 0.02 | 1/1 |
| C2 | synflood_alta | 1.000 | 0.946 | 63.20 | 64.34 | 3/3 |
| C2 | synflood_baixa | 1.000 | 0.238 | 74.72 | 116.10 | 4/4 |
| C2 | varredura_horizontal | — | — | — | — | 0/1 |
| C2 | xmas | 1.000 | 1.000 | 0.03 | 0.03 | 1/1 |
| C3 | ack_sem_syn | 0.990 | 0.995 | 0.03 | 0.03 | 1/1 |
| C3 | handshake_incompleto | 0.952 | 0.976 | 63.00 | 63.00 | 60/60 |
| C3 | null | 0.990 | 0.995 | 0.02 | 0.02 | 1/1 |
| C3 | synflood_alta | 0.997 | 0.998 | 0.89 | 1.79 | 3/3 |
| C3 | synflood_baixa | 0.996 | 0.747 | 46.39 | 77.14 | 4/4 |
| C3 | varredura_horizontal | 0.990 | 0.993 | 0.89 | 0.89 | 1/1 |
| C3 | xmas | 0.990 | 0.995 | 0.03 | 0.03 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ack_sem_syn | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.013, 0.013] |
| handshake_incompleto | C1 × C2 | 0 | 60 | qui2_corrigido | 2.6e-14 | 3.38e-13 | 1.000 [0.915, 1.000] |
| null | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.013, 0.013] |
| synflood_alta | C1 × C2 | 0 | 811 | qui2_corrigido | 5.96e-178 | 1.19e-176 | 0.898 [0.876, 0.916] |
| synflood_baixa | C1 × C2 | 0 | 163 | qui2_corrigido | 6.82e-37 | 1.02e-35 | 0.135 [0.117, 0.156] |
| varredura_horizontal | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.013, 0.013] |
| xmas | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.013, 0.013] |
| ack_sem_syn | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.013, 0.013] |
| handshake_incompleto | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.060, 0.060] |
| null | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.013, 0.013] |
| synflood_alta | C2 × C3 | 0 | 91 | qui2_corrigido | 3.93e-21 | 5.5e-20 | 0.101 [0.082, 0.122] |
| synflood_baixa | C2 × C3 | 0 | 556 | qui2_corrigido | 1.7e-122 | 3.05e-121 | 0.462 [0.433, 0.489] |
| varredura_horizontal | C2 × C3 | 0 | 300 | qui2_corrigido | 8.97e-67 | 1.52e-65 | 0.997 [0.977, 0.999] |
| xmas | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.013, 0.013] |
| ack_sem_syn | C1 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.013, 0.013] |
| handshake_incompleto | C1 × C3 | 0 | 60 | qui2_corrigido | 2.6e-14 | 3.38e-13 | 1.000 [0.915, 1.000] |
| null | C1 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.013, 0.013] |
| synflood_alta | C1 × C3 | 0 | 902 | qui2_corrigido | 9.81e-198 | 2.06e-196 | 0.999 [0.992, 1.000] |
| synflood_baixa | C1 × C3 | 0 | 719 | qui2_corrigido | 6.01e-158 | 1.14e-156 | 0.597 [0.569, 0.625] |
| varredura_horizontal | C1 × C3 | 0 | 300 | qui2_corrigido | 8.97e-67 | 1.52e-65 | 0.997 [0.977, 0.999] |
| xmas | C1 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.013, 0.013] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C1 | 79584 | 35222 | 93.8 | 8.6 |
| C2 | 70444 | 6957 | 121.1 | 9.7 |
| C3 | 71830 | 6957 | 122.4 | 9.5 |

#### Inclusão de alertas entre configurações

- C1 ⊆ C2 (traço rejeitado (D33)): 0 violações
  - divergência por janela: 0 de 9000 alertas da C1 sem alerta da C2 com a mesma chave na mesma janela
- C2 ⊆ C3 (alerta idêntico (D33)): 0 violações

### C3 × Zeek × Suricata


- Janela W = 1.0 s; τ_hs = 63.0 s; 9228 janelas completas (1384 benignas, 4473 de transição, 0 de tolerância de rótulo, 0 fora da conta).
- Tolerância de rótulo (D38): ±0 s.
- Rótulos: `data/lab/teste_s42_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C3 | Suricata | Zeek |
| --- | --- | --- | --- |
| ack_sem_syn | 1.000 [0.987, 1.000] (301/301) | 0.000 [0.000, 0.013] (0/301) | 1.000 [0.987, 1.000] (301/301) |
| handshake_incompleto | 1.000 [0.940, 1.000] (60/60) | 0.000 [0.000, 0.060] (0/60) | 0.000 [0.000, 0.060] (0/60) |
| null | 1.000 [0.987, 1.000] (301/301) | 0.000 [0.000, 0.013] (0/301) | 1.000 [0.987, 1.000] (301/301) |
| synflood_alta | 0.999 [0.994, 1.000] (902/903) | 0.175 [0.152, 0.201] (158/903) | 0.001 [0.000, 0.006] (1/903) |
| synflood_baixa | 0.597 [0.569, 0.625] (719/1204) | 0.177 [0.156, 0.199] (213/1204) | 0.000 [0.000, 0.003] (0/1204) |
| varredura_horizontal | 0.997 [0.981, 0.999] (300/301) | 0.000 [0.000, 0.013] (0/301) | 0.000 [0.000, 0.013] (0/301) |
| xmas | 1.000 [0.987, 1.000] (301/301) | 0.000 [0.000, 0.013] (0/301) | 0.010 [0.003, 0.029] (3/301) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C3 | 0.0022 [0.0007, 0.0064] | 3/1384 |
| Suricata | 0.1980 [0.1778, 0.2198] | 274/1384 |
| Zeek | 0.0051 [0.0025, 0.0104] | 7/1384 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C3 | 10.77.0.10 | 0.0022 [0.0007, 0.0064] | 0.0022 [0.0007, 0.0064] |
| Suricata | 10.77.0.10 | 0.1980 [0.1778, 0.2198] | 0.0000 [0.0000, 0.0028] |
| Zeek | 10.77.0.10 | 0.0022 [0.0007, 0.0064] | 0.0000 [0.0000, 0.0028] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C3 | ack_sem_syn | 0.990 | 0.995 | 0.03 | 0.03 | 1/1 |
| C3 | handshake_incompleto | 0.952 | 0.976 | 63.00 | 63.00 | 60/60 |
| C3 | null | 0.990 | 0.995 | 0.02 | 0.02 | 1/1 |
| C3 | synflood_alta | 0.997 | 0.998 | 0.89 | 1.79 | 3/3 |
| C3 | synflood_baixa | 0.996 | 0.747 | 46.39 | 77.14 | 4/4 |
| C3 | varredura_horizontal | 0.990 | 0.993 | 0.89 | 0.89 | 1/1 |
| C3 | xmas | 0.990 | 0.995 | 0.03 | 0.03 | 1/1 |
| Suricata | ack_sem_syn | 0.000 | — | — | — | 0/1 |
| Suricata | handshake_incompleto | 0.000 | — | — | — | 0/60 |
| Suricata | null | 0.000 | — | — | — | 0/1 |
| Suricata | synflood_alta | 0.366 | 0.237 | 1.11 | 15.74 | 3/3 |
| Suricata | synflood_baixa | 0.437 | 0.252 | 4.13 | 6.20 | 4/4 |
| Suricata | varredura_horizontal | 0.000 | — | — | — | 0/1 |
| Suricata | xmas | 0.000 | — | — | — | 0/1 |
| Zeek | ack_sem_syn | 0.977 | 0.989 | 5.04 | 5.04 | 1/1 |
| Zeek | handshake_incompleto | 0.000 | — | — | — | 0/60 |
| Zeek | null | 0.977 | 0.989 | 5.04 | 5.04 | 1/1 |
| Zeek | synflood_alta | 0.125 | 0.002 | 125.51 | 125.51 | 1/3 |
| Zeek | synflood_baixa | 0.000 | — | — | — | 0/4 |
| Zeek | varredura_horizontal | 0.000 | — | — | — | 0/1 |
| Zeek | xmas | 0.300 | 0.019 | 12.90 | 12.90 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ack_sem_syn | C3 × Zeek | 0 | 0 | exato | 1 | 1 | 0.000 [-0.013, 0.013] |
| handshake_incompleto | C3 × Zeek | 60 | 0 | qui2_corrigido | 2.6e-14 | 1.04e-13 | -1.000 [-1.000, -0.915] |
| null | C3 × Zeek | 0 | 0 | exato | 1 | 1 | 0.000 [-0.013, 0.013] |
| synflood_alta | C3 × Zeek | 901 | 0 | qui2_corrigido | 1.62e-197 | 2.27e-196 | -0.998 [-0.999, -0.991] |
| synflood_baixa | C3 × Zeek | 719 | 0 | qui2_corrigido | 6.01e-158 | 7.21e-157 | -0.597 [-0.625, -0.569] |
| varredura_horizontal | C3 × Zeek | 300 | 0 | qui2_corrigido | 8.97e-67 | 6.28e-66 | -0.997 [-0.999, -0.977] |
| xmas | C3 × Zeek | 298 | 0 | qui2_corrigido | 2.45e-66 | 1.22e-65 | -0.990 [-0.997, -0.967] |
| ack_sem_syn | C3 × Suricata | 301 | 0 | qui2_corrigido | 5.43e-67 | 5.43e-66 | -1.000 [-1.000, -0.982] |
| handshake_incompleto | C3 × Suricata | 60 | 0 | qui2_corrigido | 2.6e-14 | 1.04e-13 | -1.000 [-1.000, -0.915] |
| null | C3 × Suricata | 301 | 0 | qui2_corrigido | 5.43e-67 | 5.43e-66 | -1.000 [-1.000, -0.982] |
| synflood_alta | C3 × Suricata | 745 | 1 | qui2_corrigido | 5.96e-163 | 7.75e-162 | -0.824 [-0.847, -0.797] |
| synflood_baixa | C3 × Suricata | 584 | 78 | qui2_corrigido | 9.02e-86 | 9.93e-85 | -0.420 [-0.454, -0.385] |
| varredura_horizontal | C3 × Suricata | 300 | 0 | qui2_corrigido | 8.97e-67 | 6.28e-66 | -0.997 [-0.999, -0.977] |
| xmas | C3 × Suricata | 301 | 0 | qui2_corrigido | 5.43e-67 | 5.43e-66 | -1.000 [-1.000, -0.982] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C3 | 71830 | 6957 | 122.4 | 9.5 |
| Suricata | 36113 | None | 509.3 | 18.9 |
| Zeek | 119001 | None | 324.0 | 5.7 |

#### Faixa entre as 5 execuções do Suricata (D80)

| classe | repeticoes | TP_min | TP_max | FP_min | FP_max | P_D_min | P_D_max | P_FA_min | P_FA_max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ack_sem_syn | 5 | 0 | 0 | 274 | 274 | 0.0000 | 0.0000 | 0.1980 | 0.1980 |
| handshake_incompleto | 5 | 0 | 0 | 274 | 274 | 0.0000 | 0.0000 | 0.1980 | 0.1980 |
| null | 5 | 0 | 0 | 274 | 274 | 0.0000 | 0.0000 | 0.1980 | 0.1980 |
| synflood_alta | 5 | 158 | 158 | 274 | 274 | 0.1750 | 0.1750 | 0.1980 | 0.1980 |
| synflood_baixa | 5 | 213 | 213 | 274 | 274 | 0.1769 | 0.1769 | 0.1980 | 0.1980 |
| varredura_horizontal | 5 | 0 | 0 | 274 | 274 | 0.0000 | 0.0000 | 0.1980 | 0.1980 |
| xmas | 5 | 0 | 0 | 274 | 274 | 0.0000 | 0.0000 | 0.1980 | 0.1980 |

## Laboratório, W = 5 s

Pasta: `results/lab_w5/eval-20261128-132250`

### C1, C2 e C3


- Janela W = 5.0 s; τ_hs = 63.0 s; 1845 janelas completas (191 benignas, 923 de transição, 0 de tolerância de rótulo, 0 fora da conta).
- Tolerância de rótulo (D38): ±0 s.
- Rótulos: `data/lab/teste_s42_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C1 | C2 | C3 |
| --- | --- | --- | --- |
| ack_sem_syn | 1.000 [0.941, 1.000] (61/61) | 1.000 [0.941, 1.000] (61/61) | 1.000 [0.941, 1.000] (61/61) |
| handshake_incompleto | 0.000 [0.000, 0.060] (0/60) | 1.000 [0.940, 1.000] (60/60) | 1.000 [0.940, 1.000] (60/60) |
| null | 1.000 [0.941, 1.000] (61/61) | 1.000 [0.941, 1.000] (61/61) | 1.000 [0.941, 1.000] (61/61) |
| synflood_alta | 0.000 [0.000, 0.021] (0/183) | 1.000 [0.979, 1.000] (183/183) | 1.000 [0.979, 1.000] (183/183) |
| synflood_baixa | 0.000 [0.000, 0.015] (0/244) | 0.381 [0.322, 0.443] (93/244) | 0.807 [0.753, 0.852] (197/244) |
| varredura_horizontal | 0.000 [0.000, 0.059] (0/61) | 0.000 [0.000, 0.059] (0/61) | 1.000 [0.941, 1.000] (61/61) |
| xmas | 1.000 [0.941, 1.000] (61/61) | 1.000 [0.941, 1.000] (61/61) | 1.000 [0.941, 1.000] (61/61) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C1 | 0.0000 [0.0000, 0.0197] | 0/191 |
| C2 | 0.0000 [0.0000, 0.0197] | 0/191 |
| C3 | 0.0157 [0.0054, 0.0452] | 3/191 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C1 | 10.77.0.10 | 0.0000 [0.0000, 0.0197] | 0.0000 [0.0000, 0.0197] |
| C2 | 10.77.0.10 | 0.0000 [0.0000, 0.0197] | 0.0000 [0.0000, 0.0197] |
| C3 | 10.77.0.10 | 0.0157 [0.0054, 0.0452] | 0.0157 [0.0054, 0.0452] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | ack_sem_syn | 1.000 | 1.000 | 0.03 | 0.03 | 1/1 |
| C1 | handshake_incompleto | — | — | — | — | 0/60 |
| C1 | null | 1.000 | 1.000 | 0.02 | 0.02 | 1/1 |
| C1 | synflood_alta | — | — | — | — | 0/3 |
| C1 | synflood_baixa | — | — | — | — | 0/4 |
| C1 | varredura_horizontal | — | — | — | — | 0/1 |
| C1 | xmas | 1.000 | 1.000 | 0.03 | 0.03 | 1/1 |
| C2 | ack_sem_syn | 1.000 | 1.000 | 0.03 | 0.03 | 1/1 |
| C2 | handshake_incompleto | 1.000 | 1.000 | 63.00 | 63.00 | 60/60 |
| C2 | null | 1.000 | 1.000 | 0.02 | 0.02 | 1/1 |
| C2 | synflood_alta | 1.000 | 1.000 | 63.20 | 64.34 | 3/3 |
| C2 | synflood_baixa | 1.000 | 0.552 | 74.72 | 116.10 | 4/4 |
| C2 | varredura_horizontal | — | — | — | — | 0/1 |
| C2 | xmas | 1.000 | 1.000 | 0.03 | 0.03 | 1/1 |
| C3 | ack_sem_syn | 0.953 | 0.976 | 0.03 | 0.03 | 1/1 |
| C3 | handshake_incompleto | 0.952 | 0.976 | 63.00 | 63.00 | 60/60 |
| C3 | null | 0.953 | 0.976 | 0.02 | 0.02 | 1/1 |
| C3 | synflood_alta | 0.984 | 0.992 | 1.89 | 1.89 | 3/3 |
| C3 | synflood_baixa | 0.985 | 0.887 | 9.39 | 58.64 | 4/4 |
| C3 | varredura_horizontal | 0.953 | 0.976 | 1.89 | 1.89 | 1/1 |
| C3 | xmas | 0.953 | 0.976 | 0.03 | 0.03 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ack_sem_syn | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.059, 0.059] |
| handshake_incompleto | C1 × C2 | 0 | 60 | qui2_corrigido | 2.6e-14 | 3.64e-13 | 1.000 [0.915, 1.000] |
| null | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.059, 0.059] |
| synflood_alta | C1 × C2 | 0 | 183 | qui2_corrigido | 2.92e-41 | 5.85e-40 | 1.000 [0.971, 1.000] |
| synflood_baixa | C1 × C2 | 0 | 93 | qui2_corrigido | 1.43e-21 | 2.43e-20 | 0.381 [0.320, 0.443] |
| varredura_horizontal | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.059, 0.059] |
| xmas | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.059, 0.059] |
| ack_sem_syn | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.059, 0.059] |
| handshake_incompleto | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.060, 0.060] |
| null | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.059, 0.059] |
| synflood_alta | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.021, 0.021] |
| synflood_baixa | C2 × C3 | 0 | 104 | qui2_corrigido | 5.53e-24 | 9.95e-23 | 0.426 [0.361, 0.485] |
| varredura_horizontal | C2 × C3 | 0 | 61 | qui2_corrigido | 1.56e-14 | 2.5e-13 | 1.000 [0.916, 1.000] |
| xmas | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.059, 0.059] |
| ack_sem_syn | C1 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.059, 0.059] |
| handshake_incompleto | C1 × C3 | 0 | 60 | qui2_corrigido | 2.6e-14 | 3.64e-13 | 1.000 [0.915, 1.000] |
| null | C1 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.059, 0.059] |
| synflood_alta | C1 × C3 | 0 | 183 | qui2_corrigido | 2.92e-41 | 5.85e-40 | 1.000 [0.971, 1.000] |
| synflood_baixa | C1 × C3 | 0 | 197 | qui2_corrigido | 2.57e-44 | 5.4e-43 | 0.807 [0.751, 0.852] |
| varredura_horizontal | C1 × C3 | 0 | 61 | qui2_corrigido | 1.56e-14 | 2.5e-13 | 1.000 [0.916, 1.000] |
| xmas | C1 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.059, 0.059] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C1 | 80636 | 35222 | 93.1 | 8.5 |
| C2 | 74987 | 6957 | 121.3 | 9.1 |
| C3 | 73984 | 6957 | 121.9 | 9.2 |

#### Inclusão de alertas entre configurações

- C1 ⊆ C2 (traço rejeitado (D33)): 0 violações
  - divergência por janela: 0 de 9000 alertas da C1 sem alerta da C2 com a mesma chave na mesma janela
- C2 ⊆ C3 (alerta idêntico (D33)): 0 violações

### C3 × Zeek × Suricata


- Janela W = 5.0 s; τ_hs = 63.0 s; 1845 janelas completas (191 benignas, 923 de transição, 0 de tolerância de rótulo, 0 fora da conta).
- Tolerância de rótulo (D38): ±0 s.
- Rótulos: `data/lab/teste_s42_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C3 | Suricata | Zeek |
| --- | --- | --- | --- |
| ack_sem_syn | 1.000 [0.941, 1.000] (61/61) | 0.000 [0.000, 0.059] (0/61) | 1.000 [0.941, 1.000] (61/61) |
| handshake_incompleto | 1.000 [0.940, 1.000] (60/60) | 0.000 [0.000, 0.060] (0/60) | 0.000 [0.000, 0.060] (0/60) |
| null | 1.000 [0.941, 1.000] (61/61) | 0.000 [0.000, 0.059] (0/61) | 1.000 [0.941, 1.000] (61/61) |
| synflood_alta | 1.000 [0.979, 1.000] (183/183) | 0.628 [0.556, 0.695] (115/183) | 0.005 [0.001, 0.030] (1/183) |
| synflood_baixa | 0.807 [0.753, 0.852] (197/244) | 0.594 [0.532, 0.654] (145/244) | 0.000 [0.000, 0.015] (0/244) |
| varredura_horizontal | 1.000 [0.941, 1.000] (61/61) | 0.000 [0.000, 0.059] (0/61) | 0.000 [0.000, 0.059] (0/61) |
| xmas | 1.000 [0.941, 1.000] (61/61) | 0.000 [0.000, 0.059] (0/61) | 0.049 [0.017, 0.135] (3/61) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C3 | 0.0157 [0.0054, 0.0452] | 3/191 |
| Suricata | 0.6911 [0.6223, 0.7523] | 132/191 |
| Zeek | 0.0209 [0.0082, 0.0526] | 4/191 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C3 | 10.77.0.10 | 0.0157 [0.0054, 0.0452] | 0.0157 [0.0054, 0.0452] |
| Suricata | 10.77.0.10 | 0.6911 [0.6223, 0.7523] | 0.0000 [0.0000, 0.0197] |
| Zeek | 10.77.0.10 | 0.0157 [0.0054, 0.0452] | 0.0000 [0.0000, 0.0197] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C3 | ack_sem_syn | 0.953 | 0.976 | 0.03 | 0.03 | 1/1 |
| C3 | handshake_incompleto | 0.952 | 0.976 | 63.00 | 63.00 | 60/60 |
| C3 | null | 0.953 | 0.976 | 0.02 | 0.02 | 1/1 |
| C3 | synflood_alta | 0.984 | 0.992 | 1.89 | 1.89 | 3/3 |
| C3 | synflood_baixa | 0.985 | 0.887 | 9.39 | 58.64 | 4/4 |
| C3 | varredura_horizontal | 0.953 | 0.976 | 1.89 | 1.89 | 1/1 |
| C3 | xmas | 0.953 | 0.976 | 0.03 | 0.03 | 1/1 |
| Suricata | ack_sem_syn | 0.000 | — | — | — | 0/1 |
| Suricata | handshake_incompleto | 0.000 | — | — | — | 0/60 |
| Suricata | null | 0.000 | — | — | — | 0/1 |
| Suricata | synflood_alta | 0.466 | 0.535 | -1.00 | -0.84 | 3/3 |
| Suricata | synflood_baixa | 0.523 | 0.557 | 1.08 | 5.89 | 4/4 |
| Suricata | varredura_horizontal | 0.000 | — | — | — | 0/1 |
| Suricata | xmas | 0.000 | — | — | — | 0/1 |
| Zeek | ack_sem_syn | 0.938 | 0.968 | 5.04 | 5.04 | 1/1 |
| Zeek | handshake_incompleto | 0.000 | — | — | — | 0/60 |
| Zeek | null | 0.938 | 0.968 | 5.04 | 5.04 | 1/1 |
| Zeek | synflood_alta | 0.200 | 0.011 | 125.51 | 125.51 | 1/3 |
| Zeek | synflood_baixa | 0.000 | — | — | — | 0/4 |
| Zeek | varredura_horizontal | 0.000 | — | — | — | 0/1 |
| Zeek | xmas | 0.429 | 0.088 | 12.90 | 12.90 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ack_sem_syn | C3 × Zeek | 0 | 0 | exato | 1 | 1 | 0.000 [-0.059, 0.059] |
| handshake_incompleto | C3 × Zeek | 60 | 0 | qui2_corrigido | 2.6e-14 | 1.72e-13 | -1.000 [-1.000, -0.915] |
| null | C3 × Zeek | 0 | 0 | exato | 1 | 1 | 0.000 [-0.059, 0.059] |
| synflood_alta | C3 × Zeek | 182 | 0 | qui2_corrigido | 4.83e-41 | 6.28e-40 | -0.995 [-0.999, -0.962] |
| synflood_baixa | C3 × Zeek | 197 | 0 | qui2_corrigido | 2.57e-44 | 3.6e-43 | -0.807 [-0.852, -0.751] |
| varredura_horizontal | C3 × Zeek | 61 | 0 | qui2_corrigido | 1.56e-14 | 1.72e-13 | -1.000 [-1.000, -0.916] |
| xmas | C3 × Zeek | 58 | 0 | qui2_corrigido | 7.18e-14 | 2.87e-13 | -0.951 [-0.983, -0.847] |
| ack_sem_syn | C3 × Suricata | 61 | 0 | qui2_corrigido | 1.56e-14 | 1.72e-13 | -1.000 [-1.000, -0.916] |
| handshake_incompleto | C3 × Suricata | 60 | 0 | qui2_corrigido | 2.6e-14 | 1.72e-13 | -1.000 [-1.000, -0.915] |
| null | C3 × Suricata | 61 | 0 | qui2_corrigido | 1.56e-14 | 1.72e-13 | -1.000 [-1.000, -0.916] |
| synflood_alta | C3 × Suricata | 68 | 0 | qui2_corrigido | 4.48e-16 | 5.37e-15 | -0.372 [-0.444, -0.302] |
| synflood_baixa | C3 × Suricata | 79 | 27 | qui2_corrigido | 7.29e-07 | 2.19e-06 | -0.213 [-0.290, -0.133] |
| varredura_horizontal | C3 × Suricata | 61 | 0 | qui2_corrigido | 1.56e-14 | 1.72e-13 | -1.000 [-1.000, -0.916] |
| xmas | C3 × Suricata | 61 | 0 | qui2_corrigido | 1.56e-14 | 1.72e-13 | -1.000 [-1.000, -0.916] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C3 | 73984 | 6957 | 121.9 | 9.2 |
| Suricata | 36122 | None | 494.4 | 18.9 |
| Zeek | 130638 | None | 324.0 | 5.2 |

#### Faixa entre as 5 execuções do Suricata (D80)

| classe | repeticoes | TP_min | TP_max | FP_min | FP_max | P_D_min | P_D_max | P_FA_min | P_FA_max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ack_sem_syn | 5 | 0 | 0 | 132 | 132 | 0.0000 | 0.0000 | 0.6911 | 0.6911 |
| handshake_incompleto | 5 | 0 | 0 | 132 | 132 | 0.0000 | 0.0000 | 0.6911 | 0.6911 |
| null | 5 | 0 | 0 | 132 | 132 | 0.0000 | 0.0000 | 0.6911 | 0.6911 |
| synflood_alta | 5 | 115 | 115 | 132 | 132 | 0.6284 | 0.6284 | 0.6911 | 0.6911 |
| synflood_baixa | 5 | 145 | 145 | 132 | 132 | 0.5943 | 0.5943 | 0.6911 | 0.6911 |
| varredura_horizontal | 5 | 0 | 0 | 132 | 132 | 0.0000 | 0.0000 | 0.6911 | 0.6911 |
| xmas | 5 | 0 | 0 | 132 | 132 | 0.0000 | 0.0000 | 0.6911 | 0.6911 |

## Laboratório, W = 10 s

Pasta: `results/lab_w10/eval-20261128-132010`

### C1, C2 e C3


- Janela W = 10.0 s; τ_hs = 63.0 s; 922 janelas completas (57 benignas, 464 de transição, 0 de tolerância de rótulo, 0 fora da conta).
- Tolerância de rótulo (D38): ±0 s.
- Rótulos: `data/lab/teste_s42_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C1 | C2 | C3 |
| --- | --- | --- | --- |
| ack_sem_syn | 1.000 [0.890, 1.000] (31/31) | 1.000 [0.890, 1.000] (31/31) | 1.000 [0.890, 1.000] (31/31) |
| handshake_incompleto | 0.000 [0.000, 0.060] (0/60) | 1.000 [0.940, 1.000] (60/60) | 1.000 [0.940, 1.000] (60/60) |
| null | 1.000 [0.890, 1.000] (31/31) | 1.000 [0.890, 1.000] (31/31) | 1.000 [0.890, 1.000] (31/31) |
| synflood_alta | 0.000 [0.000, 0.040] (0/93) | 1.000 [0.960, 1.000] (93/93) | 1.000 [0.960, 1.000] (93/93) |
| synflood_baixa | 0.000 [0.000, 0.030] (0/124) | 0.524 [0.437, 0.610] (65/124) | 0.815 [0.737, 0.873] (101/124) |
| varredura_horizontal | 0.000 [0.000, 0.110] (0/31) | 0.000 [0.000, 0.110] (0/31) | 1.000 [0.890, 1.000] (31/31) |
| xmas | 1.000 [0.890, 1.000] (31/31) | 1.000 [0.890, 1.000] (31/31) | 1.000 [0.890, 1.000] (31/31) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C1 | 0.0000 [0.0000, 0.0631] | 0/57 |
| C2 | 0.0000 [0.0000, 0.0631] | 0/57 |
| C3 | 0.0351 [0.0097, 0.1192] | 2/57 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C1 | 10.77.0.10 | 0.0000 [0.0000, 0.0631] | 0.0000 [0.0000, 0.0631] |
| C2 | 10.77.0.10 | 0.0000 [0.0000, 0.0631] | 0.0000 [0.0000, 0.0631] |
| C3 | 10.77.0.10 | 0.0351 [0.0097, 0.1192] | 0.0351 [0.0097, 0.1192] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | ack_sem_syn | 1.000 | 1.000 | 0.03 | 0.03 | 1/1 |
| C1 | handshake_incompleto | — | — | — | — | 0/60 |
| C1 | null | 1.000 | 1.000 | 0.02 | 0.02 | 1/1 |
| C1 | synflood_alta | — | — | — | — | 0/3 |
| C1 | synflood_baixa | — | — | — | — | 0/4 |
| C1 | varredura_horizontal | — | — | — | — | 0/1 |
| C1 | xmas | 1.000 | 1.000 | 0.03 | 0.03 | 1/1 |
| C2 | ack_sem_syn | 1.000 | 1.000 | 0.03 | 0.03 | 1/1 |
| C2 | handshake_incompleto | 1.000 | 1.000 | 63.00 | 63.00 | 60/60 |
| C2 | null | 1.000 | 1.000 | 0.02 | 0.02 | 1/1 |
| C2 | synflood_alta | 1.000 | 1.000 | 63.20 | 64.34 | 3/3 |
| C2 | synflood_baixa | 1.000 | 0.688 | 74.72 | 116.10 | 4/4 |
| C2 | varredura_horizontal | — | — | — | — | 0/1 |
| C2 | xmas | 1.000 | 1.000 | 0.03 | 0.03 | 1/1 |
| C3 | ack_sem_syn | 0.939 | 0.969 | 0.03 | 0.03 | 1/1 |
| C3 | handshake_incompleto | 0.968 | 0.984 | 63.00 | 63.00 | 60/60 |
| C3 | null | 0.939 | 0.969 | 0.02 | 0.02 | 1/1 |
| C3 | synflood_alta | 0.979 | 0.989 | 1.89 | 1.89 | 3/3 |
| C3 | synflood_baixa | 0.981 | 0.890 | 16.89 | 64.39 | 4/4 |
| C3 | varredura_horizontal | 0.939 | 0.969 | 1.89 | 1.89 | 1/1 |
| C3 | xmas | 0.939 | 0.969 | 0.03 | 0.03 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ack_sem_syn | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.110, 0.110] |
| handshake_incompleto | C1 × C2 | 0 | 60 | qui2_corrigido | 2.6e-14 | 4.42e-13 | 1.000 [0.915, 1.000] |
| null | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.110, 0.110] |
| synflood_alta | C1 × C2 | 0 | 93 | qui2_corrigido | 1.43e-21 | 2.86e-20 | 1.000 [0.944, 1.000] |
| synflood_baixa | C1 × C2 | 0 | 65 | qui2_corrigido | 2.05e-15 | 3.69e-14 | 0.524 [0.432, 0.610] |
| varredura_horizontal | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.110, 0.110] |
| xmas | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.110, 0.110] |
| ack_sem_syn | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.110, 0.110] |
| handshake_incompleto | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.060, 0.060] |
| null | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.110, 0.110] |
| synflood_alta | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.040, 0.040] |
| synflood_baixa | C2 × C3 | 0 | 36 | qui2_corrigido | 5.43e-09 | 8.15e-08 | 0.290 [0.207, 0.369] |
| varredura_horizontal | C2 × C3 | 0 | 31 | qui2_corrigido | 7.12e-08 | 9.97e-07 | 1.000 [0.844, 1.000] |
| xmas | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.110, 0.110] |
| ack_sem_syn | C1 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.110, 0.110] |
| handshake_incompleto | C1 × C3 | 0 | 60 | qui2_corrigido | 2.6e-14 | 4.42e-13 | 1.000 [0.915, 1.000] |
| null | C1 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.110, 0.110] |
| synflood_alta | C1 × C3 | 0 | 93 | qui2_corrigido | 1.43e-21 | 2.86e-20 | 1.000 [0.944, 1.000] |
| synflood_baixa | C1 × C3 | 0 | 101 | qui2_corrigido | 2.51e-23 | 5.28e-22 | 0.815 [0.731, 0.873] |
| varredura_horizontal | C1 × C3 | 0 | 31 | qui2_corrigido | 7.12e-08 | 9.97e-07 | 1.000 [0.844, 1.000] |
| xmas | C1 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.110, 0.110] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C1 | 80819 | 35222 | 92.6 | 8.4 |
| C2 | 75154 | 6957 | 119.9 | 9.1 |
| C3 | 73263 | 6957 | 121.1 | 9.3 |

#### Inclusão de alertas entre configurações

- C1 ⊆ C2 (traço rejeitado (D33)): 0 violações
  - divergência por janela: 0 de 9000 alertas da C1 sem alerta da C2 com a mesma chave na mesma janela
- C2 ⊆ C3 (alerta idêntico (D33)): 0 violações

### C3 × Zeek × Suricata


- Janela W = 10.0 s; τ_hs = 63.0 s; 922 janelas completas (57 benignas, 464 de transição, 0 de tolerância de rótulo, 0 fora da conta).
- Tolerância de rótulo (D38): ±0 s.
- Rótulos: `data/lab/teste_s42_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C3 | Suricata | Zeek |
| --- | --- | --- | --- |
| ack_sem_syn | 1.000 [0.890, 1.000] (31/31) | 0.000 [0.000, 0.110] (0/31) | 1.000 [0.890, 1.000] (31/31) |
| handshake_incompleto | 1.000 [0.940, 1.000] (60/60) | 0.000 [0.000, 0.060] (0/60) | 0.000 [0.000, 0.060] (0/60) |
| null | 1.000 [0.890, 1.000] (31/31) | 0.000 [0.000, 0.110] (0/31) | 1.000 [0.890, 1.000] (31/31) |
| synflood_alta | 1.000 [0.960, 1.000] (93/93) | 0.871 [0.788, 0.925] (81/93) | 0.011 [0.002, 0.058] (1/93) |
| synflood_baixa | 0.815 [0.737, 0.873] (101/124) | 0.815 [0.737, 0.873] (101/124) | 0.000 [0.000, 0.030] (0/124) |
| varredura_horizontal | 1.000 [0.890, 1.000] (31/31) | 0.000 [0.000, 0.110] (0/31) | 0.000 [0.000, 0.110] (0/31) |
| xmas | 1.000 [0.890, 1.000] (31/31) | 0.000 [0.000, 0.110] (0/31) | 0.097 [0.033, 0.249] (3/31) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C3 | 0.0351 [0.0097, 0.1192] | 2/57 |
| Suricata | 0.9123 [0.8106, 0.9619] | 52/57 |
| Zeek | 0.0526 [0.0181, 0.1437] | 3/57 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C3 | 10.77.0.10 | 0.0351 [0.0097, 0.1192] | 0.0351 [0.0097, 0.1192] |
| Suricata | 10.77.0.10 | 0.9123 [0.8106, 0.9619] | 0.0000 [0.0000, 0.0631] |
| Zeek | 10.77.0.10 | 0.0351 [0.0097, 0.1192] | 0.0000 [0.0000, 0.0631] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C3 | ack_sem_syn | 0.939 | 0.969 | 0.03 | 0.03 | 1/1 |
| C3 | handshake_incompleto | 0.968 | 0.984 | 63.00 | 63.00 | 60/60 |
| C3 | null | 0.939 | 0.969 | 0.02 | 0.02 | 1/1 |
| C3 | synflood_alta | 0.979 | 0.989 | 1.89 | 1.89 | 3/3 |
| C3 | synflood_baixa | 0.981 | 0.890 | 16.89 | 64.39 | 4/4 |
| C3 | varredura_horizontal | 0.939 | 0.969 | 1.89 | 1.89 | 1/1 |
| C3 | xmas | 0.939 | 0.969 | 0.03 | 0.03 | 1/1 |
| Suricata | ack_sem_syn | 0.000 | — | — | — | 0/1 |
| Suricata | handshake_incompleto | 0.000 | — | — | — | 0/60 |
| Suricata | null | 0.000 | — | — | — | 0/1 |
| Suricata | synflood_alta | 0.609 | 0.717 | -7.36 | -5.24 | 3/3 |
| Suricata | synflood_baixa | 0.660 | 0.729 | -1.16 | 2.49 | 4/4 |
| Suricata | varredura_horizontal | 0.000 | — | — | — | 0/1 |
| Suricata | xmas | 0.000 | — | — | — | 0/1 |
| Zeek | ack_sem_syn | 0.912 | 0.954 | 5.04 | 5.04 | 1/1 |
| Zeek | handshake_incompleto | 0.000 | — | — | — | 0/60 |
| Zeek | null | 0.912 | 0.954 | 5.04 | 5.04 | 1/1 |
| Zeek | synflood_alta | 0.250 | 0.021 | 125.51 | 125.51 | 1/3 |
| Zeek | synflood_baixa | 0.000 | — | — | — | 0/4 |
| Zeek | varredura_horizontal | 0.000 | — | — | — | 0/1 |
| Zeek | xmas | 0.500 | 0.162 | 12.90 | 12.90 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ack_sem_syn | C3 × Zeek | 0 | 0 | exato | 1 | 1 | 0.000 [-0.110, 0.110] |
| handshake_incompleto | C3 × Zeek | 60 | 0 | qui2_corrigido | 2.6e-14 | 3.12e-13 | -1.000 [-1.000, -0.915] |
| null | C3 × Zeek | 0 | 0 | exato | 1 | 1 | 0.000 [-0.110, 0.110] |
| synflood_alta | C3 × Zeek | 92 | 0 | qui2_corrigido | 2.37e-21 | 3.08e-20 | -0.989 [-0.998, -0.927] |
| synflood_baixa | C3 × Zeek | 101 | 0 | qui2_corrigido | 2.51e-23 | 3.52e-22 | -0.815 [-0.873, -0.731] |
| varredura_horizontal | C3 × Zeek | 31 | 0 | qui2_corrigido | 7.12e-08 | 7.12e-07 | -1.000 [-1.000, -0.844] |
| xmas | C3 × Zeek | 28 | 0 | qui2_corrigido | 3.35e-07 | 1.68e-06 | -0.903 [-0.967, -0.715] |
| ack_sem_syn | C3 × Suricata | 31 | 0 | qui2_corrigido | 7.12e-08 | 7.12e-07 | -1.000 [-1.000, -0.844] |
| handshake_incompleto | C3 × Suricata | 60 | 0 | qui2_corrigido | 2.6e-14 | 3.12e-13 | -1.000 [-1.000, -0.915] |
| null | C3 × Suricata | 31 | 0 | qui2_corrigido | 7.12e-08 | 7.12e-07 | -1.000 [-1.000, -0.844] |
| synflood_alta | C3 × Suricata | 12 | 0 | exato | 0.000488 | 0.00195 | -0.129 [-0.212, -0.062] |
| synflood_baixa | C3 × Suricata | 16 | 16 | qui2_corrigido | 0.86 | 1 | 0.000 [-0.091, 0.091] |
| varredura_horizontal | C3 × Suricata | 31 | 0 | qui2_corrigido | 7.12e-08 | 7.12e-07 | -1.000 [-1.000, -0.844] |
| xmas | C3 × Suricata | 31 | 0 | qui2_corrigido | 7.12e-08 | 7.12e-07 | -1.000 [-1.000, -0.844] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C3 | 73263 | 6957 | 121.1 | 9.3 |
| Suricata | 36094 | None | 531.1 | 18.9 |
| Zeek | 130209 | None | 324.0 | 5.2 |

#### Faixa entre as 5 execuções do Suricata (D80)

| classe | repeticoes | TP_min | TP_max | FP_min | FP_max | P_D_min | P_D_max | P_FA_min | P_FA_max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ack_sem_syn | 5 | 0 | 0 | 52 | 52 | 0.0000 | 0.0000 | 0.9123 | 0.9123 |
| handshake_incompleto | 5 | 0 | 0 | 52 | 52 | 0.0000 | 0.0000 | 0.9123 | 0.9123 |
| null | 5 | 0 | 0 | 52 | 52 | 0.0000 | 0.0000 | 0.9123 | 0.9123 |
| synflood_alta | 5 | 81 | 81 | 52 | 52 | 0.8710 | 0.8710 | 0.9123 | 0.9123 |
| synflood_baixa | 5 | 101 | 101 | 52 | 52 | 0.8145 | 0.8145 | 0.9123 | 0.9123 |
| varredura_horizontal | 5 | 0 | 0 | 52 | 52 | 0.0000 | 0.0000 | 0.9123 | 0.9123 |
| xmas | 5 | 0 | 0 | 52 | 52 | 0.0000 | 0.0000 | 0.9123 | 0.9123 |

## CIC-IDS2017 (sexta-feira)

Pasta: `results/cicids2017/eval-20261128-130710`

### C1, C2 e C3


- Janela W = 1.0 s; τ_hs = 63.0 s; 28981 janelas completas (19421 benignas, 1735 de transição, 356 de tolerância de rótulo, 2183 fora da conta).
- Tolerância de rótulo (D38): ±60 s.
- Rótulos: `data/rotulos/cicids2017_sexta_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C1 | C2 | C3 |
| --- | --- | --- | --- |
| botnet_ares | 0.014 [0.011, 0.018] (50/3601) | 0.025 [0.020, 0.031] (90/3601) | 0.027 [0.022, 0.033] (97/3601) |
| ddos_loit | 0.536 [0.508, 0.564] (644/1201) | 0.536 [0.508, 0.564] (644/1201) | 0.551 [0.523, 0.579] (662/1201) |
| portscan_sR | 0.008 [0.001, 0.045] (1/121) | 0.091 [0.052, 0.155] (11/121) | 0.091 [0.052, 0.155] (11/121) |
| portscan_sS | 0.000 [0.000, 0.031] (0/121) | 0.488 [0.400, 0.576] (59/121) | 0.488 [0.400, 0.576] (59/121) |
| portscan_sT | 0.008 [0.001, 0.045] (1/121) | 0.686 [0.599, 0.762] (83/121) | 0.686 [0.599, 0.762] (83/121) |
| portscan_sV | 0.000 [0.000, 0.031] (0/121) | 0.083 [0.046, 0.145] (10/121) | 0.083 [0.046, 0.145] (10/121) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C1 | 0.0228 [0.0208, 0.0250] | 442/19421 |
| C2 | 0.0387 [0.0360, 0.0415] | 751/19421 |
| C3 | 0.0427 [0.0399, 0.0456] | 829/19421 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C1 | 192.168.10.50 | 0.0004 [0.0002, 0.0008] | 0.0000 [0.0000, 0.0002] |
| C1 | 192.168.10.51 | 0.0000 [0.0000, 0.0002] | 0.0000 [0.0000, 0.0002] |
| C2 | 192.168.10.50 | 0.0004 [0.0002, 0.0008] | 0.0000 [0.0000, 0.0002] |
| C2 | 192.168.10.51 | 0.0000 [0.0000, 0.0002] | 0.0000 [0.0000, 0.0002] |
| C3 | 192.168.10.50 | 0.0005 [0.0002, 0.0009] | 0.0001 [0.0000, 0.0003] |
| C3 | 192.168.10.51 | 0.0000 [0.0000, 0.0002] | 0.0000 [0.0000, 0.0002] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | botnet_ares | 0.102 | 0.024 | 105.43 | 1049.04 | 5/5 |
| C1 | ddos_loit | 0.593 | 0.563 | 38.55 | 38.55 | 1/1 |
| C1 | portscan_sR | 0.002 | 0.004 | 3.63 | 3.63 | 1/1 |
| C1 | portscan_sS | 0.000 | — | — | — | 0/1 |
| C1 | portscan_sT | 0.002 | 0.004 | 104.53 | 104.53 | 1/1 |
| C1 | portscan_sV | 0.000 | — | — | — | 0/1 |
| C2 | botnet_ares | 0.107 | 0.041 | 105.43 | 169.46 | 5/5 |
| C2 | ddos_loit | 0.462 | 0.496 | 38.55 | 38.55 | 1/1 |
| C2 | portscan_sR | 0.014 | 0.025 | 3.63 | 3.63 | 1/1 |
| C2 | portscan_sS | 0.073 | 0.127 | 108.47 | 108.47 | 1/1 |
| C2 | portscan_sT | 0.100 | 0.174 | 78.18 | 78.18 | 1/1 |
| C2 | portscan_sV | 0.013 | 0.023 | 64.75 | 64.75 | 1/1 |
| C3 | botnet_ares | 0.105 | 0.043 | 105.43 | 169.46 | 5/5 |
| C3 | ddos_loit | 0.444 | 0.492 | 38.55 | 38.55 | 1/1 |
| C3 | portscan_sR | 0.013 | 0.023 | 3.63 | 3.63 | 1/1 |
| C3 | portscan_sS | 0.066 | 0.117 | 108.47 | 108.47 | 1/1 |
| C3 | portscan_sT | 0.091 | 0.161 | 78.18 | 78.18 | 1/1 |
| C3 | portscan_sV | 0.012 | 0.021 | 64.75 | 64.75 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| botnet_ares | C1 × C2 | 0 | 40 | qui2_corrigido | 6.98e-10 | 9.08e-09 | 0.011 [0.008, 0.015] |
| ddos_loit | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.002, 0.002] |
| portscan_sR | C1 × C2 | 0 | 10 | exato | 0.00195 | 0.0195 | 0.083 [0.032, 0.147] |
| portscan_sS | C1 × C2 | 0 | 59 | qui2_corrigido | 4.32e-14 | 6.91e-13 | 0.488 [0.395, 0.576] |
| portscan_sT | C1 × C2 | 0 | 82 | qui2_corrigido | 3.72e-19 | 6.7e-18 | 0.678 [0.583, 0.754] |
| portscan_sV | C1 × C2 | 0 | 10 | exato | 0.00195 | 0.0195 | 0.083 [0.034, 0.145] |
| botnet_ares | C2 × C3 | 0 | 7 | exato | 0.0156 | 0.0938 | 0.002 [0.000, 0.004] |
| ddos_loit | C2 × C3 | 0 | 18 | exato | 7.63e-06 | 9.16e-05 | 0.015 [0.008, 0.022] |
| portscan_sR | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.030, 0.030] |
| portscan_sS | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.016, 0.016] |
| portscan_sT | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.020, 0.020] |
| portscan_sV | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.030, 0.030] |
| botnet_ares | C1 × C3 | 0 | 47 | qui2_corrigido | 1.95e-11 | 2.73e-10 | 0.013 [0.010, 0.017] |
| ddos_loit | C1 × C3 | 0 | 18 | exato | 7.63e-06 | 9.16e-05 | 0.015 [0.008, 0.022] |
| portscan_sR | C1 × C3 | 0 | 10 | exato | 0.00195 | 0.0195 | 0.083 [0.032, 0.147] |
| portscan_sS | C1 × C3 | 0 | 59 | qui2_corrigido | 4.32e-14 | 6.91e-13 | 0.488 [0.395, 0.576] |
| portscan_sT | C1 × C3 | 0 | 82 | qui2_corrigido | 3.72e-19 | 6.7e-18 | 0.678 [0.583, 0.754] |
| portscan_sV | C1 × C3 | 0 | 10 | exato | 0.00195 | 0.0195 | 0.083 [0.034, 0.145] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C1 | 72450 | 81810 | 211.3 | 138.0 |
| C2 | 76326 | 81213 | 218.0 | 131.0 |
| C3 | 71363 | 81213 | 219.6 | 140.1 |

#### Inclusão de alertas entre configurações

- C1 ⊆ C2 (traço rejeitado (D33)): 0 violações
  - divergência por janela: 0 de 4080 alertas da C1 sem alerta da C2 com a mesma chave na mesma janela
- C2 ⊆ C3 (alerta idêntico (D33)): 0 violações

### C1–C3, tolerância de rótulo 0 s


- Janela W = 1.0 s; τ_hs = 63.0 s; 28981 janelas completas (19777 benignas, 1735 de transição, 0 de tolerância de rótulo, 2183 fora da conta).
- Tolerância de rótulo (D38): ±0 s.
- Rótulos: `data/rotulos/cicids2017_sexta_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C1 | C2 | C3 |
| --- | --- | --- | --- |
| botnet_ares | 0.014 [0.011, 0.018] (50/3601) | 0.025 [0.020, 0.031] (90/3601) | 0.027 [0.022, 0.033] (97/3601) |
| ddos_loit | 0.536 [0.508, 0.564] (644/1201) | 0.536 [0.508, 0.564] (644/1201) | 0.551 [0.523, 0.579] (662/1201) |
| portscan_sR | 0.008 [0.001, 0.045] (1/121) | 0.091 [0.052, 0.155] (11/121) | 0.091 [0.052, 0.155] (11/121) |
| portscan_sS | 0.000 [0.000, 0.031] (0/121) | 0.488 [0.400, 0.576] (59/121) | 0.488 [0.400, 0.576] (59/121) |
| portscan_sT | 0.008 [0.001, 0.045] (1/121) | 0.686 [0.599, 0.762] (83/121) | 0.686 [0.599, 0.762] (83/121) |
| portscan_sV | 0.000 [0.000, 0.031] (0/121) | 0.083 [0.046, 0.145] (10/121) | 0.083 [0.046, 0.145] (10/121) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C1 | 0.0228 [0.0208, 0.0249] | 450/19777 |
| C2 | 0.0384 [0.0358, 0.0412] | 760/19777 |
| C3 | 0.0425 [0.0398, 0.0454] | 841/19777 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C1 | 192.168.10.50 | 0.0004 [0.0002, 0.0008] | 0.0000 [0.0000, 0.0002] |
| C1 | 192.168.10.51 | 0.0000 [0.0000, 0.0002] | 0.0000 [0.0000, 0.0002] |
| C2 | 192.168.10.50 | 0.0004 [0.0002, 0.0008] | 0.0000 [0.0000, 0.0002] |
| C2 | 192.168.10.51 | 0.0000 [0.0000, 0.0002] | 0.0000 [0.0000, 0.0002] |
| C3 | 192.168.10.50 | 0.0005 [0.0002, 0.0009] | 0.0001 [0.0000, 0.0003] |
| C3 | 192.168.10.51 | 0.0000 [0.0000, 0.0002] | 0.0000 [0.0000, 0.0002] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | botnet_ares | 0.100 | 0.024 | 105.43 | 1049.04 | 5/5 |
| C1 | ddos_loit | 0.589 | 0.561 | 38.55 | 38.55 | 1/1 |
| C1 | portscan_sR | 0.002 | 0.003 | 3.63 | 3.63 | 1/1 |
| C1 | portscan_sS | 0.000 | — | — | — | 0/1 |
| C1 | portscan_sT | 0.002 | 0.003 | 104.53 | 104.53 | 1/1 |
| C1 | portscan_sV | 0.000 | — | — | — | 0/1 |
| C2 | botnet_ares | 0.106 | 0.040 | 105.43 | 169.46 | 5/5 |
| C2 | ddos_loit | 0.459 | 0.494 | 38.55 | 38.55 | 1/1 |
| C2 | portscan_sR | 0.014 | 0.025 | 3.63 | 3.63 | 1/1 |
| C2 | portscan_sS | 0.072 | 0.126 | 108.47 | 108.47 | 1/1 |
| C2 | portscan_sT | 0.098 | 0.172 | 78.18 | 78.18 | 1/1 |
| C2 | portscan_sV | 0.013 | 0.022 | 64.75 | 64.75 | 1/1 |
| C3 | botnet_ares | 0.103 | 0.043 | 105.43 | 169.46 | 5/5 |
| C3 | ddos_loit | 0.440 | 0.490 | 38.55 | 38.55 | 1/1 |
| C3 | portscan_sR | 0.013 | 0.023 | 3.63 | 3.63 | 1/1 |
| C3 | portscan_sS | 0.066 | 0.116 | 108.47 | 108.47 | 1/1 |
| C3 | portscan_sT | 0.090 | 0.159 | 78.18 | 78.18 | 1/1 |
| C3 | portscan_sV | 0.012 | 0.021 | 64.75 | 64.75 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| botnet_ares | C1 × C2 | 0 | 40 | qui2_corrigido | 6.98e-10 | 9.08e-09 | 0.011 [0.008, 0.015] |
| ddos_loit | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.002, 0.002] |
| portscan_sR | C1 × C2 | 0 | 10 | exato | 0.00195 | 0.0195 | 0.083 [0.032, 0.147] |
| portscan_sS | C1 × C2 | 0 | 59 | qui2_corrigido | 4.32e-14 | 6.91e-13 | 0.488 [0.395, 0.576] |
| portscan_sT | C1 × C2 | 0 | 82 | qui2_corrigido | 3.72e-19 | 6.7e-18 | 0.678 [0.583, 0.754] |
| portscan_sV | C1 × C2 | 0 | 10 | exato | 0.00195 | 0.0195 | 0.083 [0.034, 0.145] |
| botnet_ares | C2 × C3 | 0 | 7 | exato | 0.0156 | 0.0938 | 0.002 [0.000, 0.004] |
| ddos_loit | C2 × C3 | 0 | 18 | exato | 7.63e-06 | 9.16e-05 | 0.015 [0.008, 0.022] |
| portscan_sR | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.030, 0.030] |
| portscan_sS | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.016, 0.016] |
| portscan_sT | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.020, 0.020] |
| portscan_sV | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.030, 0.030] |
| botnet_ares | C1 × C3 | 0 | 47 | qui2_corrigido | 1.95e-11 | 2.73e-10 | 0.013 [0.010, 0.017] |
| ddos_loit | C1 × C3 | 0 | 18 | exato | 7.63e-06 | 9.16e-05 | 0.015 [0.008, 0.022] |
| portscan_sR | C1 × C3 | 0 | 10 | exato | 0.00195 | 0.0195 | 0.083 [0.032, 0.147] |
| portscan_sS | C1 × C3 | 0 | 59 | qui2_corrigido | 4.32e-14 | 6.91e-13 | 0.488 [0.395, 0.576] |
| portscan_sT | C1 × C3 | 0 | 82 | qui2_corrigido | 3.72e-19 | 6.7e-18 | 0.678 [0.583, 0.754] |
| portscan_sV | C1 × C3 | 0 | 10 | exato | 0.00195 | 0.0195 | 0.083 [0.034, 0.145] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C1 | 72450 | 81810 | 211.3 | 138.0 |
| C2 | 76326 | 81213 | 218.0 | 131.0 |
| C3 | 71363 | 81213 | 219.6 | 140.1 |

#### Inclusão de alertas entre configurações

- C1 ⊆ C2 (traço rejeitado (D33)): 0 violações
  - divergência por janela: 0 de 4080 alertas da C1 sem alerta da C2 com a mesma chave na mesma janela
- C2 ⊆ C3 (alerta idêntico (D33)): 0 violações

### C1–C3, tolerância de rótulo 300 s


- Janela W = 1.0 s; τ_hs = 63.0 s; 28981 janelas completas (17097 benignas, 1735 de transição, 2680 de tolerância de rótulo, 2183 fora da conta).
- Tolerância de rótulo (D38): ±300 s.
- Rótulos: `data/rotulos/cicids2017_sexta_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C1 | C2 | C3 |
| --- | --- | --- | --- |
| botnet_ares | 0.014 [0.011, 0.018] (50/3601) | 0.025 [0.020, 0.031] (90/3601) | 0.027 [0.022, 0.033] (97/3601) |
| ddos_loit | 0.536 [0.508, 0.564] (644/1201) | 0.536 [0.508, 0.564] (644/1201) | 0.551 [0.523, 0.579] (662/1201) |
| portscan_sR | 0.008 [0.001, 0.045] (1/121) | 0.091 [0.052, 0.155] (11/121) | 0.091 [0.052, 0.155] (11/121) |
| portscan_sS | 0.000 [0.000, 0.031] (0/121) | 0.488 [0.400, 0.576] (59/121) | 0.488 [0.400, 0.576] (59/121) |
| portscan_sT | 0.008 [0.001, 0.045] (1/121) | 0.686 [0.599, 0.762] (83/121) | 0.686 [0.599, 0.762] (83/121) |
| portscan_sV | 0.000 [0.000, 0.031] (0/121) | 0.083 [0.046, 0.145] (10/121) | 0.083 [0.046, 0.145] (10/121) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C1 | 0.0222 [0.0201, 0.0245] | 379/17097 |
| C2 | 0.0388 [0.0360, 0.0418] | 663/17097 |
| C3 | 0.0426 [0.0397, 0.0457] | 728/17097 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C1 | 192.168.10.50 | 0.0005 [0.0002, 0.0009] | 0.0000 [0.0000, 0.0002] |
| C1 | 192.168.10.51 | 0.0000 [0.0000, 0.0002] | 0.0000 [0.0000, 0.0002] |
| C2 | 192.168.10.50 | 0.0005 [0.0002, 0.0009] | 0.0000 [0.0000, 0.0002] |
| C2 | 192.168.10.51 | 0.0000 [0.0000, 0.0002] | 0.0000 [0.0000, 0.0002] |
| C3 | 192.168.10.50 | 0.0005 [0.0003, 0.0010] | 0.0001 [0.0000, 0.0003] |
| C3 | 192.168.10.51 | 0.0000 [0.0000, 0.0002] | 0.0000 [0.0000, 0.0002] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | botnet_ares | 0.117 | 0.025 | 105.43 | 1049.04 | 5/5 |
| C1 | ddos_loit | 0.630 | 0.579 | 38.55 | 38.55 | 1/1 |
| C1 | portscan_sR | 0.003 | 0.004 | 3.63 | 3.63 | 1/1 |
| C1 | portscan_sS | 0.000 | — | — | — | 0/1 |
| C1 | portscan_sT | 0.003 | 0.004 | 104.53 | 104.53 | 1/1 |
| C1 | portscan_sV | 0.000 | — | — | — | 0/1 |
| C2 | botnet_ares | 0.120 | 0.041 | 105.43 | 169.46 | 5/5 |
| C2 | ddos_loit | 0.493 | 0.514 | 38.55 | 38.55 | 1/1 |
| C2 | portscan_sR | 0.016 | 0.028 | 3.63 | 3.63 | 1/1 |
| C2 | portscan_sS | 0.082 | 0.140 | 108.47 | 108.47 | 1/1 |
| C2 | portscan_sT | 0.111 | 0.191 | 78.18 | 78.18 | 1/1 |
| C2 | portscan_sV | 0.015 | 0.025 | 64.75 | 64.75 | 1/1 |
| C3 | botnet_ares | 0.118 | 0.044 | 105.43 | 169.46 | 5/5 |
| C3 | ddos_loit | 0.476 | 0.511 | 38.55 | 38.55 | 1/1 |
| C3 | portscan_sR | 0.015 | 0.026 | 3.63 | 3.63 | 1/1 |
| C3 | portscan_sS | 0.075 | 0.130 | 108.47 | 108.47 | 1/1 |
| C3 | portscan_sT | 0.102 | 0.178 | 78.18 | 78.18 | 1/1 |
| C3 | portscan_sV | 0.014 | 0.023 | 64.75 | 64.75 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| botnet_ares | C1 × C2 | 0 | 40 | qui2_corrigido | 6.98e-10 | 9.08e-09 | 0.011 [0.008, 0.015] |
| ddos_loit | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.002, 0.002] |
| portscan_sR | C1 × C2 | 0 | 10 | exato | 0.00195 | 0.0195 | 0.083 [0.032, 0.147] |
| portscan_sS | C1 × C2 | 0 | 59 | qui2_corrigido | 4.32e-14 | 6.91e-13 | 0.488 [0.395, 0.576] |
| portscan_sT | C1 × C2 | 0 | 82 | qui2_corrigido | 3.72e-19 | 6.7e-18 | 0.678 [0.583, 0.754] |
| portscan_sV | C1 × C2 | 0 | 10 | exato | 0.00195 | 0.0195 | 0.083 [0.034, 0.145] |
| botnet_ares | C2 × C3 | 0 | 7 | exato | 0.0156 | 0.0938 | 0.002 [0.000, 0.004] |
| ddos_loit | C2 × C3 | 0 | 18 | exato | 7.63e-06 | 9.16e-05 | 0.015 [0.008, 0.022] |
| portscan_sR | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.030, 0.030] |
| portscan_sS | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.016, 0.016] |
| portscan_sT | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.020, 0.020] |
| portscan_sV | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.030, 0.030] |
| botnet_ares | C1 × C3 | 0 | 47 | qui2_corrigido | 1.95e-11 | 2.73e-10 | 0.013 [0.010, 0.017] |
| ddos_loit | C1 × C3 | 0 | 18 | exato | 7.63e-06 | 9.16e-05 | 0.015 [0.008, 0.022] |
| portscan_sR | C1 × C3 | 0 | 10 | exato | 0.00195 | 0.0195 | 0.083 [0.032, 0.147] |
| portscan_sS | C1 × C3 | 0 | 59 | qui2_corrigido | 4.32e-14 | 6.91e-13 | 0.488 [0.395, 0.576] |
| portscan_sT | C1 × C3 | 0 | 82 | qui2_corrigido | 3.72e-19 | 6.7e-18 | 0.678 [0.583, 0.754] |
| portscan_sV | C1 × C3 | 0 | 10 | exato | 0.00195 | 0.0195 | 0.083 [0.034, 0.145] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C1 | 72450 | 81810 | 211.3 | 138.0 |
| C2 | 76326 | 81213 | 218.0 | 131.0 |
| C3 | 71363 | 81213 | 219.6 | 140.1 |

#### Inclusão de alertas entre configurações

- C1 ⊆ C2 (traço rejeitado (D33)): 0 violações
  - divergência por janela: 0 de 4080 alertas da C1 sem alerta da C2 com a mesma chave na mesma janela
- C2 ⊆ C3 (alerta idêntico (D33)): 0 violações

### C3 × Zeek × Suricata


- Janela W = 1.0 s; τ_hs = 63.0 s; 28981 janelas completas (19421 benignas, 1735 de transição, 356 de tolerância de rótulo, 2183 fora da conta).
- Tolerância de rótulo (D38): ±60 s.
- Rótulos: `data/rotulos/cicids2017_sexta_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C3 | Suricata | Zeek |
| --- | --- | --- | --- |
| botnet_ares | 0.027 [0.022, 0.033] (97/3601) | 0.245 [0.231, 0.259] (881/3601) | 0.052 [0.046, 0.060] (189/3601) |
| ddos_loit | 0.551 [0.523, 0.579] (662/1201) | 0.241 [0.218, 0.266] (290/1201) | 0.932 [0.916, 0.945] (1119/1201) |
| portscan_sR | 0.091 [0.052, 0.155] (11/121) | 0.008 [0.001, 0.045] (1/121) | 0.240 [0.172, 0.323] (29/121) |
| portscan_sS | 0.488 [0.400, 0.576] (59/121) | 0.008 [0.001, 0.045] (1/121) | 0.504 [0.416, 0.592] (61/121) |
| portscan_sT | 0.686 [0.599, 0.762] (83/121) | 0.017 [0.005, 0.058] (2/121) | 0.702 [0.616, 0.777] (85/121) |
| portscan_sV | 0.083 [0.046, 0.145] (10/121) | 0.000 [0.000, 0.031] (0/121) | 0.223 [0.158, 0.305] (27/121) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C3 | 0.0427 [0.0399, 0.0456] | 829/19421 |
| Suricata | 0.3204 [0.3138, 0.3270] | 6222/19421 |
| Zeek | 0.1591 [0.1540, 0.1643] | 3090/19421 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C3 | 192.168.10.50 | 0.0005 [0.0002, 0.0009] | 0.0001 [0.0000, 0.0003] |
| C3 | 192.168.10.51 | 0.0000 [0.0000, 0.0002] | 0.0000 [0.0000, 0.0002] |
| Suricata | 192.168.10.50 | 0.0091 [0.0079, 0.0106] | 0.0000 [0.0000, 0.0002] |
| Suricata | 192.168.10.51 | 0.0000 [0.0000, 0.0002] | 0.0000 [0.0000, 0.0002] |
| Zeek | 192.168.10.50 | 0.0045 [0.0037, 0.0056] | 0.0000 [0.0000, 0.0002] |
| Zeek | 192.168.10.51 | 0.0000 [0.0000, 0.0002] | 0.0000 [0.0000, 0.0002] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C3 | botnet_ares | 0.105 | 0.043 | 105.43 | 169.46 | 5/5 |
| C3 | ddos_loit | 0.444 | 0.492 | 38.55 | 38.55 | 1/1 |
| C3 | portscan_sR | 0.013 | 0.023 | 3.63 | 3.63 | 1/1 |
| C3 | portscan_sS | 0.066 | 0.117 | 108.47 | 108.47 | 1/1 |
| C3 | portscan_sT | 0.091 | 0.161 | 78.18 | 78.18 | 1/1 |
| C3 | portscan_sV | 0.012 | 0.021 | 64.75 | 64.75 | 1/1 |
| Suricata | botnet_ares | 0.124 | 0.165 | 36.71 | 41.27 | 5/5 |
| Suricata | ddos_loit | 0.045 | 0.075 | 42.26 | 42.26 | 1/1 |
| Suricata | portscan_sR | 0.000 | 0.000 | 9.63 | 9.63 | 1/1 |
| Suricata | portscan_sS | 0.000 | 0.000 | 98.98 | 98.98 | 1/1 |
| Suricata | portscan_sT | 0.000 | 0.001 | 66.40 | 66.40 | 1/1 |
| Suricata | portscan_sV | 0.000 | — | — | — | 0/1 |
| Zeek | botnet_ares | 0.058 | 0.055 | 68.40 | 166.48 | 5/5 |
| Zeek | ddos_loit | 0.266 | 0.414 | 31.81 | 31.81 | 1/1 |
| Zeek | portscan_sR | 0.009 | 0.018 | 7.39 | 7.39 | 1/1 |
| Zeek | portscan_sS | 0.019 | 0.037 | 50.54 | 50.54 | 1/1 |
| Zeek | portscan_sT | 0.027 | 0.052 | 19.12 | 19.12 | 1/1 |
| Zeek | portscan_sV | 0.009 | 0.017 | 6.76 | 6.76 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| botnet_ares | C3 × Zeek | 19 | 111 | qui2_corrigido | 1.45e-15 | 1.16e-14 | 0.026 [0.020, 0.032] |
| ddos_loit | C3 × Zeek | 1 | 458 | qui2_corrigido | 1.59e-100 | 1.75e-99 | 0.381 [0.353, 0.408] |
| portscan_sR | C3 × Zeek | 0 | 18 | exato | 7.63e-06 | 4.58e-05 | 0.149 [0.085, 0.220] |
| portscan_sS | C3 × Zeek | 0 | 2 | exato | 0.5 | 1 | 0.017 [-0.011, 0.044] |
| portscan_sT | C3 × Zeek | 0 | 2 | exato | 0.5 | 1 | 0.017 [-0.013, 0.047] |
| portscan_sV | C3 × Zeek | 0 | 17 | exato | 1.53e-05 | 7.63e-05 | 0.140 [0.078, 0.211] |
| botnet_ares | C3 × Suricata | 51 | 835 | qui2_corrigido | 1.66e-152 | 2e-151 | 0.218 [0.203, 0.232] |
| ddos_loit | C3 × Suricata | 450 | 78 | qui2_corrigido | 1.22e-58 | 1.22e-57 | -0.310 [-0.342, -0.276] |
| portscan_sR | C3 × Suricata | 11 | 1 | exato | 0.00635 | 0.019 | -0.083 [-0.148, -0.028] |
| portscan_sS | C3 × Suricata | 58 | 0 | qui2_corrigido | 7.18e-14 | 5.03e-13 | -0.479 [-0.568, -0.385] |
| portscan_sT | C3 × Suricata | 81 | 0 | qui2_corrigido | 6.17e-19 | 5.56e-18 | -0.669 [-0.746, -0.573] |
| portscan_sV | C3 × Suricata | 10 | 0 | exato | 0.00195 | 0.00781 | -0.083 [-0.145, -0.034] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C3 | 71363 | 81213 | 219.6 | 140.1 |
| Suricata | 140076 | None | 849.6 | 71.4 |
| Zeek | 104535 | None | 168.3 | 95.6 |

#### Faixa entre as 5 execuções do Suricata (D80)

| classe | repeticoes | TP_min | TP_max | FP_min | FP_max | P_D_min | P_D_max | P_FA_min | P_FA_max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| botnet_ares | 5 | 875 | 884 | 6210 | 6222 | 0.2430 | 0.2455 | 0.3198 | 0.3204 |
| ddos_loit | 5 | 290 | 290 | 6210 | 6222 | 0.2415 | 0.2415 | 0.3198 | 0.3204 |
| portscan_sR | 5 | 1 | 1 | 6210 | 6222 | 0.0083 | 0.0083 | 0.3198 | 0.3204 |
| portscan_sS | 5 | 1 | 1 | 6210 | 6222 | 0.0083 | 0.0083 | 0.3198 | 0.3204 |
| portscan_sT | 5 | 2 | 2 | 6210 | 6222 | 0.0165 | 0.0165 | 0.3198 | 0.3204 |
| portscan_sV | 5 | 0 | 0 | 6210 | 6222 | 0.0000 | 0.0000 | 0.3198 | 0.3204 |

## CIC-DDoS2019 ("First Day")

Pasta: `results/cicddos2019/eval-20261128-121030`

### C1, C2 e C3


- Janela W = 1.0 s; τ_hs = 63.0 s; 28496 janelas completas (2309 benignas, 441 de transição, 419 de tolerância de rótulo, 0 fora da conta).
- Tolerância de rótulo (D38): ±60 s.
- Rótulos: `data/rotulos/cicddos2019_dia1_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C1 | C2 | C3 |
| --- | --- | --- | --- |
| ddos_ldap | 0.000 [0.000, 0.007] (0/541) | 0.000 [0.000, 0.007] (0/541) | 0.006 [0.002, 0.016] (3/541) |
| ddos_mssql | 0.000 [0.000, 0.007] (0/541) | 0.000 [0.000, 0.007] (0/541) | 0.068 [0.050, 0.093] (37/541) |
| ddos_netbios | 0.002 [0.000, 0.010] (1/541) | 0.002 [0.000, 0.010] (1/541) | 0.002 [0.000, 0.010] (1/541) |
| ddos_portmap | 0.000 [0.000, 0.008] (0/481) | 0.000 [0.000, 0.008] (0/481) | 0.010 [0.004, 0.024] (5/481) |
| ddos_udp | 0.000 [0.000, 0.006] (0/601) | 0.000 [0.000, 0.006] (0/601) | 0.005 [0.002, 0.015] (3/601) |
| ddos_udplag | 0.000 [0.000, 0.006] (0/601) | 0.000 [0.000, 0.006] (0/601) | 0.018 [0.010, 0.032] (11/601) |
| synflood | 0.000 [0.000, 0.000] (0/22021) | 0.022 [0.020, 0.024] (490/22021) | 0.068 [0.064, 0.071] (1489/22021) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C1 | 0.0000 [0.0000, 0.0017] | 0/2309 |
| C2 | 0.0307 [0.0244, 0.0386] | 71/2309 |
| C3 | 0.0411 [0.0338, 0.0500] | 95/2309 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C1 | 192.168.50.4 | 0.0000 [0.0000, 0.0017] | 0.0000 [0.0000, 0.0017] |
| C2 | 192.168.50.4 | 0.0000 [0.0000, 0.0017] | 0.0000 [0.0000, 0.0017] |
| C3 | 192.168.50.4 | 0.0069 [0.0043, 0.0112] | 0.0069 [0.0043, 0.0112] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | ddos_ldap | — | — | — | — | 0/1 |
| C1 | ddos_mssql | — | — | — | — | 0/1 |
| C1 | ddos_netbios | 1.000 | 0.004 | 214.70 | 214.70 | 1/1 |
| C1 | ddos_portmap | — | — | — | — | 0/1 |
| C1 | ddos_udp | — | — | — | — | 0/1 |
| C1 | ddos_udplag | — | — | — | — | 0/1 |
| C1 | synflood | — | — | — | — | 0/1 |
| C2 | ddos_ldap | 0.000 | — | — | — | 0/1 |
| C2 | ddos_mssql | 0.000 | — | — | — | 0/1 |
| C2 | ddos_netbios | 0.014 | 0.003 | 214.70 | 214.70 | 1/1 |
| C2 | ddos_portmap | 0.000 | — | — | — | 0/1 |
| C2 | ddos_udp | 0.000 | — | — | — | 0/1 |
| C2 | ddos_udplag | 0.000 | — | — | — | 0/1 |
| C2 | synflood | 0.873 | 0.043 | 140.77 | 140.77 | 1/1 |
| C3 | ddos_ldap | 0.031 | 0.009 | 104.19 | 104.19 | 1/1 |
| C3 | ddos_mssql | 0.280 | 0.110 | 87.19 | 87.19 | 1/1 |
| C3 | ddos_netbios | 0.010 | 0.003 | 214.70 | 214.70 | 1/1 |
| C3 | ddos_portmap | 0.050 | 0.017 | 180.19 | 180.19 | 1/1 |
| C3 | ddos_udp | 0.031 | 0.009 | 17.19 | 17.19 | 1/1 |
| C3 | ddos_udplag | 0.104 | 0.031 | 19.19 | 19.19 | 1/1 |
| C3 | synflood | 0.940 | 0.126 | 78.19 | 78.19 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ddos_ldap | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.007, 0.007] |
| ddos_mssql | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.007, 0.007] |
| ddos_netbios | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_portmap | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_udp | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.006, 0.006] |
| ddos_udplag | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.006, 0.006] |
| synflood | C1 × C2 | 0 | 490 | qui2_corrigido | 3.88e-108 | 7.37e-107 | 0.022 [0.020, 0.024] |
| ddos_ldap | C2 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.006 [-0.002, 0.016] |
| ddos_mssql | C2 × C3 | 0 | 37 | qui2_corrigido | 3.25e-09 | 5.85e-08 | 0.068 [0.049, 0.093] |
| ddos_netbios | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_portmap | C2 × C3 | 0 | 5 | exato | 0.0625 | 0.875 | 0.010 [0.000, 0.024] |
| ddos_udp | C2 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.005 [-0.002, 0.015] |
| ddos_udplag | C2 × C3 | 0 | 11 | exato | 0.000977 | 0.0156 | 0.018 [0.008, 0.032] |
| synflood | C2 × C3 | 0 | 999 | qui2_corrigido | 8.06e-219 | 1.61e-217 | 0.045 [0.043, 0.048] |
| ddos_ldap | C1 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.006 [-0.002, 0.016] |
| ddos_mssql | C1 × C3 | 0 | 37 | qui2_corrigido | 3.25e-09 | 5.85e-08 | 0.068 [0.049, 0.093] |
| ddos_netbios | C1 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_portmap | C1 × C3 | 0 | 5 | exato | 0.0625 | 0.875 | 0.010 [0.000, 0.024] |
| ddos_udp | C1 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.005 [-0.002, 0.015] |
| ddos_udplag | C1 × C3 | 0 | 11 | exato | 0.000977 | 0.0156 | 0.018 [0.008, 0.032] |
| synflood | C1 × C3 | 0 | 1489 | qui2_corrigido | 0 | 0 | 0.068 [0.064, 0.071] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C1 | 96523 | 2909849 | 4134.5 | 635.9 |
| C2 | 98502 | 784740 | 6437.0 | 623.1 |
| C3 | 109604 | 784740 | 6434.8 | 560.0 |

#### Inclusão de alertas entre configurações

- C1 ⊆ C2 (traço rejeitado (D33)): 0 violações
  - divergência por janela: 0 de 3 alertas da C1 sem alerta da C2 com a mesma chave na mesma janela
- C2 ⊆ C3 (alerta idêntico (D33)): 0 violações

### C1–C3, tolerância de rótulo 0 s


- Janela W = 1.0 s; τ_hs = 63.0 s; 28496 janelas completas (2728 benignas, 441 de transição, 0 de tolerância de rótulo, 0 fora da conta).
- Tolerância de rótulo (D38): ±0 s.
- Rótulos: `data/rotulos/cicddos2019_dia1_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C1 | C2 | C3 |
| --- | --- | --- | --- |
| ddos_ldap | 0.000 [0.000, 0.007] (0/541) | 0.000 [0.000, 0.007] (0/541) | 0.006 [0.002, 0.016] (3/541) |
| ddos_mssql | 0.000 [0.000, 0.007] (0/541) | 0.000 [0.000, 0.007] (0/541) | 0.068 [0.050, 0.093] (37/541) |
| ddos_netbios | 0.002 [0.000, 0.010] (1/541) | 0.002 [0.000, 0.010] (1/541) | 0.002 [0.000, 0.010] (1/541) |
| ddos_portmap | 0.000 [0.000, 0.008] (0/481) | 0.000 [0.000, 0.008] (0/481) | 0.010 [0.004, 0.024] (5/481) |
| ddos_udp | 0.000 [0.000, 0.006] (0/601) | 0.000 [0.000, 0.006] (0/601) | 0.005 [0.002, 0.015] (3/601) |
| ddos_udplag | 0.000 [0.000, 0.006] (0/601) | 0.000 [0.000, 0.006] (0/601) | 0.018 [0.010, 0.032] (11/601) |
| synflood | 0.000 [0.000, 0.000] (0/22021) | 0.022 [0.020, 0.024] (490/22021) | 0.068 [0.064, 0.071] (1489/22021) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C1 | 0.0000 [0.0000, 0.0014] | 0/2728 |
| C2 | 0.0308 [0.0249, 0.0380] | 84/2728 |
| C3 | 0.0422 [0.0352, 0.0504] | 115/2728 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C1 | 192.168.50.4 | 0.0000 [0.0000, 0.0014] | 0.0000 [0.0000, 0.0014] |
| C2 | 192.168.50.4 | 0.0000 [0.0000, 0.0014] | 0.0000 [0.0000, 0.0014] |
| C3 | 192.168.50.4 | 0.0073 [0.0048, 0.0113] | 0.0073 [0.0048, 0.0113] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | ddos_ldap | — | — | — | — | 0/1 |
| C1 | ddos_mssql | — | — | — | — | 0/1 |
| C1 | ddos_netbios | 1.000 | 0.004 | 214.70 | 214.70 | 1/1 |
| C1 | ddos_portmap | — | — | — | — | 0/1 |
| C1 | ddos_udp | — | — | — | — | 0/1 |
| C1 | ddos_udplag | — | — | — | — | 0/1 |
| C1 | synflood | — | — | — | — | 0/1 |
| C2 | ddos_ldap | 0.000 | — | — | — | 0/1 |
| C2 | ddos_mssql | 0.000 | — | — | — | 0/1 |
| C2 | ddos_netbios | 0.012 | 0.003 | 214.70 | 214.70 | 1/1 |
| C2 | ddos_portmap | 0.000 | — | — | — | 0/1 |
| C2 | ddos_udp | 0.000 | — | — | — | 0/1 |
| C2 | ddos_udplag | 0.000 | — | — | — | 0/1 |
| C2 | synflood | 0.854 | 0.043 | 140.77 | 140.77 | 1/1 |
| C3 | ddos_ldap | 0.025 | 0.009 | 104.19 | 104.19 | 1/1 |
| C3 | ddos_mssql | 0.243 | 0.107 | 87.19 | 87.19 | 1/1 |
| C3 | ddos_netbios | 0.009 | 0.003 | 214.70 | 214.70 | 1/1 |
| C3 | ddos_portmap | 0.042 | 0.017 | 180.19 | 180.19 | 1/1 |
| C3 | ddos_udp | 0.025 | 0.008 | 17.19 | 17.19 | 1/1 |
| C3 | ddos_udplag | 0.087 | 0.030 | 19.19 | 19.19 | 1/1 |
| C3 | synflood | 0.928 | 0.126 | 78.19 | 78.19 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ddos_ldap | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.007, 0.007] |
| ddos_mssql | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.007, 0.007] |
| ddos_netbios | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_portmap | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_udp | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.006, 0.006] |
| ddos_udplag | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.006, 0.006] |
| synflood | C1 × C2 | 0 | 490 | qui2_corrigido | 3.88e-108 | 7.37e-107 | 0.022 [0.020, 0.024] |
| ddos_ldap | C2 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.006 [-0.002, 0.016] |
| ddos_mssql | C2 × C3 | 0 | 37 | qui2_corrigido | 3.25e-09 | 5.85e-08 | 0.068 [0.049, 0.093] |
| ddos_netbios | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_portmap | C2 × C3 | 0 | 5 | exato | 0.0625 | 0.875 | 0.010 [0.000, 0.024] |
| ddos_udp | C2 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.005 [-0.002, 0.015] |
| ddos_udplag | C2 × C3 | 0 | 11 | exato | 0.000977 | 0.0156 | 0.018 [0.008, 0.032] |
| synflood | C2 × C3 | 0 | 999 | qui2_corrigido | 8.06e-219 | 1.61e-217 | 0.045 [0.043, 0.048] |
| ddos_ldap | C1 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.006 [-0.002, 0.016] |
| ddos_mssql | C1 × C3 | 0 | 37 | qui2_corrigido | 3.25e-09 | 5.85e-08 | 0.068 [0.049, 0.093] |
| ddos_netbios | C1 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_portmap | C1 × C3 | 0 | 5 | exato | 0.0625 | 0.875 | 0.010 [0.000, 0.024] |
| ddos_udp | C1 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.005 [-0.002, 0.015] |
| ddos_udplag | C1 × C3 | 0 | 11 | exato | 0.000977 | 0.0156 | 0.018 [0.008, 0.032] |
| synflood | C1 × C3 | 0 | 1489 | qui2_corrigido | 0 | 0 | 0.068 [0.064, 0.071] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C1 | 96523 | 2909849 | 4134.5 | 635.9 |
| C2 | 98502 | 784740 | 6437.0 | 623.1 |
| C3 | 109604 | 784740 | 6434.8 | 560.0 |

#### Inclusão de alertas entre configurações

- C1 ⊆ C2 (traço rejeitado (D33)): 0 violações
  - divergência por janela: 0 de 3 alertas da C1 sem alerta da C2 com a mesma chave na mesma janela
- C2 ⊆ C3 (alerta idêntico (D33)): 0 violações

### C1–C3, tolerância de rótulo 300 s


- Janela W = 1.0 s; τ_hs = 63.0 s; 28496 janelas completas (237 benignas, 441 de transição, 2491 de tolerância de rótulo, 0 fora da conta).
- Tolerância de rótulo (D38): ±300 s.
- Rótulos: `data/rotulos/cicddos2019_dia1_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C1 | C2 | C3 |
| --- | --- | --- | --- |
| ddos_ldap | 0.000 [0.000, 0.007] (0/541) | 0.000 [0.000, 0.007] (0/541) | 0.006 [0.002, 0.016] (3/541) |
| ddos_mssql | 0.000 [0.000, 0.007] (0/541) | 0.000 [0.000, 0.007] (0/541) | 0.068 [0.050, 0.093] (37/541) |
| ddos_netbios | 0.002 [0.000, 0.010] (1/541) | 0.002 [0.000, 0.010] (1/541) | 0.002 [0.000, 0.010] (1/541) |
| ddos_portmap | 0.000 [0.000, 0.008] (0/481) | 0.000 [0.000, 0.008] (0/481) | 0.010 [0.004, 0.024] (5/481) |
| ddos_udp | 0.000 [0.000, 0.006] (0/601) | 0.000 [0.000, 0.006] (0/601) | 0.005 [0.002, 0.015] (3/601) |
| ddos_udplag | 0.000 [0.000, 0.006] (0/601) | 0.000 [0.000, 0.006] (0/601) | 0.018 [0.010, 0.032] (11/601) |
| synflood | 0.000 [0.000, 0.000] (0/22021) | 0.022 [0.020, 0.024] (490/22021) | 0.068 [0.064, 0.071] (1489/22021) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C1 | 0.0000 [0.0000, 0.0160] | 0/237 |
| C2 | 0.0464 [0.0261, 0.0812] | 11/237 |
| C3 | 0.0759 [0.0486, 0.1168] | 18/237 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C1 | 192.168.50.4 | 0.0000 [0.0000, 0.0160] | 0.0000 [0.0000, 0.0160] |
| C2 | 192.168.50.4 | 0.0000 [0.0000, 0.0160] | 0.0000 [0.0000, 0.0160] |
| C3 | 192.168.50.4 | 0.0084 [0.0023, 0.0302] | 0.0084 [0.0023, 0.0302] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | ddos_ldap | — | — | — | — | 0/1 |
| C1 | ddos_mssql | — | — | — | — | 0/1 |
| C1 | ddos_netbios | 1.000 | 0.004 | 214.70 | 214.70 | 1/1 |
| C1 | ddos_portmap | — | — | — | — | 0/1 |
| C1 | ddos_udp | — | — | — | — | 0/1 |
| C1 | ddos_udplag | — | — | — | — | 0/1 |
| C1 | synflood | — | — | — | — | 0/1 |
| C2 | ddos_ldap | 0.000 | — | — | — | 0/1 |
| C2 | ddos_mssql | 0.000 | — | — | — | 0/1 |
| C2 | ddos_netbios | 0.083 | 0.004 | 214.70 | 214.70 | 1/1 |
| C2 | ddos_portmap | 0.000 | — | — | — | 0/1 |
| C2 | ddos_udp | 0.000 | — | — | — | 0/1 |
| C2 | ddos_udplag | 0.000 | — | — | — | 0/1 |
| C2 | synflood | 0.978 | 0.044 | 140.77 | 140.77 | 1/1 |
| C3 | ddos_ldap | 0.143 | 0.011 | 104.19 | 104.19 | 1/1 |
| C3 | ddos_mssql | 0.673 | 0.124 | 87.19 | 87.19 | 1/1 |
| C3 | ddos_netbios | 0.053 | 0.004 | 214.70 | 214.70 | 1/1 |
| C3 | ddos_portmap | 0.217 | 0.020 | 180.19 | 180.19 | 1/1 |
| C3 | ddos_udp | 0.143 | 0.010 | 17.19 | 17.19 | 1/1 |
| C3 | ddos_udplag | 0.379 | 0.035 | 19.19 | 19.19 | 1/1 |
| C3 | synflood | 0.988 | 0.127 | 78.19 | 78.19 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ddos_ldap | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.007, 0.007] |
| ddos_mssql | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.007, 0.007] |
| ddos_netbios | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_portmap | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_udp | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.006, 0.006] |
| ddos_udplag | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.006, 0.006] |
| synflood | C1 × C2 | 0 | 490 | qui2_corrigido | 3.88e-108 | 7.37e-107 | 0.022 [0.020, 0.024] |
| ddos_ldap | C2 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.006 [-0.002, 0.016] |
| ddos_mssql | C2 × C3 | 0 | 37 | qui2_corrigido | 3.25e-09 | 5.85e-08 | 0.068 [0.049, 0.093] |
| ddos_netbios | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_portmap | C2 × C3 | 0 | 5 | exato | 0.0625 | 0.875 | 0.010 [0.000, 0.024] |
| ddos_udp | C2 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.005 [-0.002, 0.015] |
| ddos_udplag | C2 × C3 | 0 | 11 | exato | 0.000977 | 0.0156 | 0.018 [0.008, 0.032] |
| synflood | C2 × C3 | 0 | 999 | qui2_corrigido | 8.06e-219 | 1.61e-217 | 0.045 [0.043, 0.048] |
| ddos_ldap | C1 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.006 [-0.002, 0.016] |
| ddos_mssql | C1 × C3 | 0 | 37 | qui2_corrigido | 3.25e-09 | 5.85e-08 | 0.068 [0.049, 0.093] |
| ddos_netbios | C1 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_portmap | C1 × C3 | 0 | 5 | exato | 0.0625 | 0.875 | 0.010 [0.000, 0.024] |
| ddos_udp | C1 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.005 [-0.002, 0.015] |
| ddos_udplag | C1 × C3 | 0 | 11 | exato | 0.000977 | 0.0156 | 0.018 [0.008, 0.032] |
| synflood | C1 × C3 | 0 | 1489 | qui2_corrigido | 0 | 0 | 0.068 [0.064, 0.071] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C1 | 96523 | 2909849 | 4134.5 | 635.9 |
| C2 | 98502 | 784740 | 6437.0 | 623.1 |
| C3 | 109604 | 784740 | 6434.8 | 560.0 |

#### Inclusão de alertas entre configurações

- C1 ⊆ C2 (traço rejeitado (D33)): 0 violações
  - divergência por janela: 0 de 3 alertas da C1 sem alerta da C2 com a mesma chave na mesma janela
- C2 ⊆ C3 (alerta idêntico (D33)): 0 violações

### C1–C3, recorte da rajada (D76)


- Janela W = 1.0 s; τ_hs = 63.0 s; 28496 janelas completas (2309 benignas, 441 de transição, 419 de tolerância de rótulo, 21480 fora da conta).
- Tolerância de rótulo (D38): ±60 s.
- Rótulos: `data/rotulos/cicddos2019_dia1_labels_recorte.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C1 | C2 | C3 |
| --- | --- | --- | --- |
| ddos_ldap | 0.000 [0.000, 0.007] (0/541) | 0.000 [0.000, 0.007] (0/541) | 0.006 [0.002, 0.016] (3/541) |
| ddos_mssql | 0.000 [0.000, 0.007] (0/541) | 0.000 [0.000, 0.007] (0/541) | 0.068 [0.050, 0.093] (37/541) |
| ddos_netbios | 0.002 [0.000, 0.010] (1/541) | 0.002 [0.000, 0.010] (1/541) | 0.002 [0.000, 0.010] (1/541) |
| ddos_portmap | 0.000 [0.000, 0.008] (0/481) | 0.000 [0.000, 0.008] (0/481) | 0.010 [0.004, 0.024] (5/481) |
| ddos_udp | 0.000 [0.000, 0.006] (0/601) | 0.000 [0.000, 0.006] (0/601) | 0.005 [0.002, 0.015] (3/601) |
| ddos_udplag | 0.000 [0.000, 0.006] (0/601) | 0.000 [0.000, 0.006] (0/601) | 0.018 [0.010, 0.032] (11/601) |
| synflood | 0.000 [0.000, 0.007] (0/541) | 0.889 [0.860, 0.913] (481/541) | 0.967 [0.948, 0.979] (523/541) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C1 | 0.0000 [0.0000, 0.0017] | 0/2309 |
| C2 | 0.0307 [0.0244, 0.0386] | 71/2309 |
| C3 | 0.0411 [0.0338, 0.0500] | 95/2309 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C1 | 192.168.50.4 | 0.0000 [0.0000, 0.0017] | 0.0000 [0.0000, 0.0017] |
| C2 | 192.168.50.4 | 0.0000 [0.0000, 0.0017] | 0.0000 [0.0000, 0.0017] |
| C3 | 192.168.50.4 | 0.0069 [0.0043, 0.0112] | 0.0069 [0.0043, 0.0112] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | ddos_ldap | — | — | — | — | 0/1 |
| C1 | ddos_mssql | — | — | — | — | 0/1 |
| C1 | ddos_netbios | 1.000 | 0.004 | 214.70 | 214.70 | 1/1 |
| C1 | ddos_portmap | — | — | — | — | 0/1 |
| C1 | ddos_udp | — | — | — | — | 0/1 |
| C1 | ddos_udplag | — | — | — | — | 0/1 |
| C1 | synflood | — | — | — | — | 0/1 |
| C2 | ddos_ldap | 0.000 | — | — | — | 0/1 |
| C2 | ddos_mssql | 0.000 | — | — | — | 0/1 |
| C2 | ddos_netbios | 0.014 | 0.003 | 214.70 | 214.70 | 1/1 |
| C2 | ddos_portmap | 0.000 | — | — | — | 0/1 |
| C2 | ddos_udp | 0.000 | — | — | — | 0/1 |
| C2 | ddos_udplag | 0.000 | — | — | — | 0/1 |
| C2 | synflood | 0.871 | 0.880 | 80.77 | 80.77 | 1/1 |
| C3 | ddos_ldap | 0.031 | 0.009 | 104.19 | 104.19 | 1/1 |
| C3 | ddos_mssql | 0.280 | 0.110 | 87.19 | 87.19 | 1/1 |
| C3 | ddos_netbios | 0.010 | 0.003 | 214.70 | 214.70 | 1/1 |
| C3 | ddos_portmap | 0.050 | 0.017 | 180.19 | 180.19 | 1/1 |
| C3 | ddos_udp | 0.031 | 0.009 | 17.19 | 17.19 | 1/1 |
| C3 | ddos_udplag | 0.104 | 0.031 | 19.19 | 19.19 | 1/1 |
| C3 | synflood | 0.846 | 0.903 | 18.19 | 18.19 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ddos_ldap | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.007, 0.007] |
| ddos_mssql | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.007, 0.007] |
| ddos_netbios | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_portmap | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_udp | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.006, 0.006] |
| ddos_udplag | C1 × C2 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.006, 0.006] |
| synflood | C1 × C2 | 0 | 481 | qui2_corrigido | 3.52e-106 | 7.05e-105 | 0.889 [0.859, 0.913] |
| ddos_ldap | C2 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.006 [-0.002, 0.016] |
| ddos_mssql | C2 × C3 | 0 | 37 | qui2_corrigido | 3.25e-09 | 5.85e-08 | 0.068 [0.049, 0.093] |
| ddos_netbios | C2 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_portmap | C2 × C3 | 0 | 5 | exato | 0.0625 | 0.875 | 0.010 [0.000, 0.024] |
| ddos_udp | C2 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.005 [-0.002, 0.015] |
| ddos_udplag | C2 × C3 | 0 | 11 | exato | 0.000977 | 0.0156 | 0.018 [0.008, 0.032] |
| synflood | C2 × C3 | 0 | 42 | qui2_corrigido | 2.51e-10 | 4.77e-09 | 0.078 [0.056, 0.103] |
| ddos_ldap | C1 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.006 [-0.002, 0.016] |
| ddos_mssql | C1 × C3 | 0 | 37 | qui2_corrigido | 3.25e-09 | 5.85e-08 | 0.068 [0.049, 0.093] |
| ddos_netbios | C1 × C3 | 0 | 0 | exato | 1 | 1 | 0.000 [-0.008, 0.008] |
| ddos_portmap | C1 × C3 | 0 | 5 | exato | 0.0625 | 0.875 | 0.010 [0.000, 0.024] |
| ddos_udp | C1 × C3 | 0 | 3 | exato | 0.25 | 1 | 0.005 [-0.002, 0.015] |
| ddos_udplag | C1 × C3 | 0 | 11 | exato | 0.000977 | 0.0156 | 0.018 [0.008, 0.032] |
| synflood | C1 × C3 | 0 | 523 | qui2_corrigido | 2.56e-115 | 5.38e-114 | 0.967 [0.947, 0.979] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C1 | 96523 | 2909849 | 4134.5 | 635.9 |
| C2 | 98502 | 784740 | 6437.0 | 623.1 |
| C3 | 109604 | 784740 | 6434.8 | 560.0 |

#### Inclusão de alertas entre configurações

- C1 ⊆ C2 (traço rejeitado (D33)): 0 violações
  - divergência por janela: 0 de 3 alertas da C1 sem alerta da C2 com a mesma chave na mesma janela
- C2 ⊆ C3 (alerta idêntico (D33)): 0 violações

### C3 × Zeek × Suricata


- Janela W = 1.0 s; τ_hs = 63.0 s; 28496 janelas completas (2309 benignas, 441 de transição, 419 de tolerância de rótulo, 0 fora da conta).
- Tolerância de rótulo (D38): ±60 s.
- Rótulos: `data/rotulos/cicddos2019_dia1_labels.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C3 | Suricata | Zeek |
| --- | --- | --- | --- |
| ddos_ldap | 0.006 [0.002, 0.016] (3/541) | 0.891 [0.862, 0.915] (482/541) | 0.377 [0.337, 0.419] (204/541) |
| ddos_mssql | 0.068 [0.050, 0.093] (37/541) | 0.804 [0.769, 0.835] (435/541) | 0.787 [0.751, 0.820] (426/541) |
| ddos_netbios | 0.002 [0.000, 0.010] (1/541) | 0.022 [0.013, 0.038] (12/541) | 0.140 [0.114, 0.172] (76/541) |
| ddos_portmap | 0.010 [0.004, 0.024] (5/481) | 0.004 [0.001, 0.015] (2/481) | 0.067 [0.048, 0.092] (32/481) |
| ddos_udp | 0.005 [0.002, 0.015] (3/601) | 0.010 [0.005, 0.022] (6/601) | 0.121 [0.098, 0.150] (73/601) |
| ddos_udplag | 0.018 [0.010, 0.032] (11/601) | 0.000 [0.000, 0.006] (0/601) | 0.063 [0.046, 0.086] (38/601) |
| synflood | 0.068 [0.064, 0.071] (1489/22021) | 0.007 [0.006, 0.008] (157/22021) | 0.080 [0.076, 0.084] (1761/22021) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C3 | 0.0411 [0.0338, 0.0500] | 95/2309 |
| Suricata | 0.5318 [0.5114, 0.5521] | 1228/2309 |
| Zeek | 0.1217 [0.1090, 0.1357] | 281/2309 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C3 | 192.168.50.4 | 0.0069 [0.0043, 0.0112] | 0.0069 [0.0043, 0.0112] |
| Suricata | 192.168.50.4 | 0.0160 [0.0116, 0.0220] | 0.0000 [0.0000, 0.0017] |
| Zeek | 192.168.50.4 | 0.0645 [0.0552, 0.0753] | 0.0000 [0.0000, 0.0017] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C3 | ddos_ldap | 0.031 | 0.009 | 104.19 | 104.19 | 1/1 |
| C3 | ddos_mssql | 0.280 | 0.110 | 87.19 | 87.19 | 1/1 |
| C3 | ddos_netbios | 0.010 | 0.003 | 214.70 | 214.70 | 1/1 |
| C3 | ddos_portmap | 0.050 | 0.017 | 180.19 | 180.19 | 1/1 |
| C3 | ddos_udp | 0.031 | 0.009 | 17.19 | 17.19 | 1/1 |
| C3 | ddos_udplag | 0.104 | 0.031 | 19.19 | 19.19 | 1/1 |
| C3 | synflood | 0.940 | 0.126 | 78.19 | 78.19 | 1/1 |
| Suricata | ddos_ldap | 0.282 | 0.428 | 54.31 | 54.31 | 1/1 |
| Suricata | ddos_mssql | 0.262 | 0.395 | 3.82 | 3.82 | 1/1 |
| Suricata | ddos_netbios | 0.010 | 0.013 | 87.80 | 87.80 | 1/1 |
| Suricata | ddos_portmap | 0.002 | 0.002 | 192.57 | 192.57 | 1/1 |
| Suricata | ddos_udp | 0.005 | 0.007 | 183.06 | 183.06 | 1/1 |
| Suricata | ddos_udplag | 0.000 | — | — | — | 0/1 |
| Suricata | synflood | 0.113 | 0.013 | 118.60 | 118.60 | 1/1 |
| Zeek | ddos_ldap | 0.421 | 0.398 | 22.61 | 22.61 | 1/1 |
| Zeek | ddos_mssql | 0.603 | 0.683 | 22.50 | 22.50 | 1/1 |
| Zeek | ddos_netbios | 0.213 | 0.169 | 11.56 | 11.56 | 1/1 |
| Zeek | ddos_portmap | 0.102 | 0.081 | 5.45 | 5.45 | 1/1 |
| Zeek | ddos_udp | 0.206 | 0.153 | 6.09 | 6.09 | 1/1 |
| Zeek | ddos_udplag | 0.119 | 0.083 | 6.64 | 6.64 | 1/1 |
| Zeek | synflood | 0.862 | 0.146 | 18.77 | 18.77 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ddos_ldap | C3 × Zeek | 3 | 204 | qui2_corrigido | 6.25e-44 | 6.25e-43 | 0.372 [0.330, 0.413] |
| ddos_mssql | C3 × Zeek | 2 | 391 | qui2_corrigido | 2.68e-85 | 2.95e-84 | 0.719 [0.677, 0.755] |
| ddos_netbios | C3 × Zeek | 0 | 75 | qui2_corrigido | 1.29e-17 | 1.16e-16 | 0.139 [0.111, 0.170] |
| ddos_portmap | C3 × Zeek | 5 | 32 | qui2_corrigido | 1.92e-05 | 0.000115 | 0.056 [0.032, 0.083] |
| ddos_udp | C3 × Zeek | 3 | 73 | qui2_corrigido | 2.48e-15 | 1.98e-14 | 0.116 [0.091, 0.145] |
| ddos_udplag | C3 × Zeek | 10 | 37 | qui2_corrigido | 0.000149 | 0.000746 | 0.045 [0.023, 0.069] |
| synflood | C3 × Zeek | 928 | 1200 | qui2_corrigido | 4.24e-09 | 2.97e-08 | 0.012 [0.008, 0.016] |
| ddos_ldap | C3 × Suricata | 0 | 479 | qui2_corrigido | 9.6e-106 | 1.25e-104 | 0.885 [0.854, 0.909] |
| ddos_mssql | C3 × Suricata | 2 | 400 | qui2_corrigido | 2.94e-87 | 3.53e-86 | 0.736 [0.694, 0.771] |
| ddos_netbios | C3 × Suricata | 1 | 12 | exato | 0.00342 | 0.0103 | 0.020 [0.008, 0.037] |
| ddos_portmap | C3 × Suricata | 5 | 2 | exato | 0.453 | 0.906 | -0.006 [-0.020, 0.006] |
| ddos_udp | C3 × Suricata | 3 | 6 | exato | 0.508 | 0.906 | 0.005 [-0.006, 0.017] |
| ddos_udplag | C3 × Suricata | 11 | 0 | exato | 0.000977 | 0.00391 | -0.018 [-0.032, -0.008] |
| synflood | C3 × Suricata | 1336 | 4 | qui2_corrigido | 1.82e-289 | 2.54e-288 | -0.060 [-0.064, -0.057] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C3 | 109604 | 784740 | 6434.8 | 560.0 |
| Suricata | 329964 | None | 714.8 | 186.0 |
| Zeek | 141114 | None | 4654.3 | 434.9 |

#### Faixa entre as 5 execuções do Suricata (D80)

| classe | repeticoes | TP_min | TP_max | FP_min | FP_max | P_D_min | P_D_max | P_FA_min | P_FA_max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ddos_ldap | 5 | 482 | 482 | 1228 | 1228 | 0.8909 | 0.8909 | 0.5318 | 0.5318 |
| ddos_mssql | 5 | 435 | 435 | 1228 | 1228 | 0.8041 | 0.8041 | 0.5318 | 0.5318 |
| ddos_netbios | 5 | 12 | 12 | 1228 | 1228 | 0.0222 | 0.0222 | 0.5318 | 0.5318 |
| ddos_portmap | 5 | 2 | 2 | 1228 | 1228 | 0.0042 | 0.0042 | 0.5318 | 0.5318 |
| ddos_udp | 5 | 6 | 6 | 1228 | 1228 | 0.0100 | 0.0100 | 0.5318 | 0.5318 |
| ddos_udplag | 5 | 0 | 0 | 1228 | 1228 | 0.0000 | 0.0000 | 0.5318 | 0.5318 |
| synflood | 5 | 157 | 186 | 1228 | 1228 | 0.0071 | 0.0084 | 0.5318 | 0.5318 |

### C3 × Zeek × Suricata, recorte da rajada


- Janela W = 1.0 s; τ_hs = 63.0 s; 28496 janelas completas (2309 benignas, 441 de transição, 419 de tolerância de rótulo, 21480 fora da conta).
- Tolerância de rótulo (D38): ±60 s.
- Rótulos: `data/rotulos/cicddos2019_dia1_labels_recorte.csv` (problemas encontrados: 0).

#### P_D por classe e configuração (IC de Wilson 95%)

| Classe | C3 | Suricata | Zeek |
| --- | --- | --- | --- |
| ddos_ldap | 0.006 [0.002, 0.016] (3/541) | 0.891 [0.862, 0.915] (482/541) | 0.377 [0.337, 0.419] (204/541) |
| ddos_mssql | 0.068 [0.050, 0.093] (37/541) | 0.804 [0.769, 0.835] (435/541) | 0.787 [0.751, 0.820] (426/541) |
| ddos_netbios | 0.002 [0.000, 0.010] (1/541) | 0.022 [0.013, 0.038] (12/541) | 0.140 [0.114, 0.172] (76/541) |
| ddos_portmap | 0.010 [0.004, 0.024] (5/481) | 0.004 [0.001, 0.015] (2/481) | 0.067 [0.048, 0.092] (32/481) |
| ddos_udp | 0.005 [0.002, 0.015] (3/601) | 0.010 [0.005, 0.022] (6/601) | 0.121 [0.098, 0.150] (73/601) |
| ddos_udplag | 0.018 [0.010, 0.032] (11/601) | 0.000 [0.000, 0.006] (0/601) | 0.063 [0.046, 0.086] (38/601) |
| synflood | 0.967 [0.948, 0.979] (523/541) | 0.283 [0.246, 0.322] (153/541) | 0.896 [0.868, 0.919] (485/541) |

#### P_FA por configuração

| Config | P_FA [IC 95%] | FP/(FP+TN) |
| --- | --- | --- |
| C3 | 0.0411 [0.0338, 0.0500] | 95/2309 |
| Suricata | 0.5318 [0.5114, 0.5521] | 1228/2309 |
| Zeek | 0.1217 [0.1090, 0.1357] | 281/2309 |

##### P_FA por servidor monitorado (D36)

| Config | Servidor | P_FA (qualquer alerta) [IC] | P_FA do agregador [IC] |
| --- | --- | --- | --- |
| C3 | 192.168.50.4 | 0.0069 [0.0043, 0.0112] | 0.0069 [0.0043, 0.0112] |
| Suricata | 192.168.50.4 | 0.0160 [0.0116, 0.0220] | 0.0000 [0.0000, 0.0017] |
| Zeek | 192.168.50.4 | 0.0645 [0.0552, 0.0753] | 0.0000 [0.0000, 0.0017] |

#### Precisão, F1 e latência

| Config | Classe | Precisão | F1 | Latência mediana (s) | Latência p95 (s) | Episódios detectados |
| --- | --- | --- | --- | --- | --- | --- |
| C3 | ddos_ldap | 0.031 | 0.009 | 104.19 | 104.19 | 1/1 |
| C3 | ddos_mssql | 0.280 | 0.110 | 87.19 | 87.19 | 1/1 |
| C3 | ddos_netbios | 0.010 | 0.003 | 214.70 | 214.70 | 1/1 |
| C3 | ddos_portmap | 0.050 | 0.017 | 180.19 | 180.19 | 1/1 |
| C3 | ddos_udp | 0.031 | 0.009 | 17.19 | 17.19 | 1/1 |
| C3 | ddos_udplag | 0.104 | 0.031 | 19.19 | 19.19 | 1/1 |
| C3 | synflood | 0.846 | 0.903 | 18.19 | 18.19 | 1/1 |
| Suricata | ddos_ldap | 0.282 | 0.428 | 54.31 | 54.31 | 1/1 |
| Suricata | ddos_mssql | 0.262 | 0.395 | 3.82 | 3.82 | 1/1 |
| Suricata | ddos_netbios | 0.010 | 0.013 | 87.80 | 87.80 | 1/1 |
| Suricata | ddos_portmap | 0.002 | 0.002 | 192.57 | 192.57 | 1/1 |
| Suricata | ddos_udp | 0.005 | 0.007 | 183.06 | 183.06 | 1/1 |
| Suricata | ddos_udplag | 0.000 | — | — | — | 0/1 |
| Suricata | synflood | 0.111 | 0.159 | 58.60 | 58.60 | 1/1 |
| Zeek | ddos_ldap | 0.421 | 0.398 | 22.61 | 22.61 | 1/1 |
| Zeek | ddos_mssql | 0.603 | 0.683 | 22.50 | 22.50 | 1/1 |
| Zeek | ddos_netbios | 0.213 | 0.169 | 11.56 | 11.56 | 1/1 |
| Zeek | ddos_portmap | 0.102 | 0.081 | 5.45 | 5.45 | 1/1 |
| Zeek | ddos_udp | 0.206 | 0.153 | 6.09 | 6.09 | 1/1 |
| Zeek | ddos_udplag | 0.119 | 0.083 | 6.64 | 6.64 | 1/1 |
| Zeek | synflood | 0.633 | 0.742 | 17.81 | 17.81 | 1/1 |

#### McNemar (janelas positivas pareadas, correção de Holm)

| Classe | A × B | só A | só B | Método | p | p (Holm) | ΔP_D (B−A) [IC 95%] |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ddos_ldap | C3 × Zeek | 3 | 204 | qui2_corrigido | 6.25e-44 | 6.25e-43 | 0.372 [0.330, 0.413] |
| ddos_mssql | C3 × Zeek | 2 | 391 | qui2_corrigido | 2.68e-85 | 3.21e-84 | 0.719 [0.677, 0.755] |
| ddos_netbios | C3 × Zeek | 0 | 75 | qui2_corrigido | 1.29e-17 | 1.16e-16 | 0.139 [0.111, 0.170] |
| ddos_portmap | C3 × Zeek | 5 | 32 | qui2_corrigido | 1.92e-05 | 0.000115 | 0.056 [0.032, 0.083] |
| ddos_udp | C3 × Zeek | 3 | 73 | qui2_corrigido | 2.48e-15 | 1.98e-14 | 0.116 [0.091, 0.145] |
| ddos_udplag | C3 × Zeek | 10 | 37 | qui2_corrigido | 0.000149 | 0.000746 | 0.045 [0.023, 0.069] |
| synflood | C3 × Zeek | 38 | 0 | qui2_corrigido | 1.95e-09 | 1.36e-08 | -0.070 [-0.095, -0.050] |
| ddos_ldap | C3 × Suricata | 0 | 479 | qui2_corrigido | 9.6e-106 | 1.34e-104 | 0.885 [0.854, 0.909] |
| ddos_mssql | C3 × Suricata | 2 | 400 | qui2_corrigido | 2.94e-87 | 3.83e-86 | 0.736 [0.694, 0.771] |
| ddos_netbios | C3 × Suricata | 1 | 12 | exato | 0.00342 | 0.0103 | 0.020 [0.008, 0.037] |
| ddos_portmap | C3 × Suricata | 5 | 2 | exato | 0.453 | 0.906 | -0.006 [-0.020, 0.006] |
| ddos_udp | C3 × Suricata | 3 | 6 | exato | 0.508 | 0.906 | 0.005 [-0.006, 0.017] |
| ddos_udplag | C3 × Suricata | 11 | 0 | exato | 0.000977 | 0.00391 | -0.018 [-0.032, -0.008] |
| synflood | C3 × Suricata | 370 | 0 | qui2_corrigido | 5.09e-82 | 5.6e-81 | -0.684 [-0.721, -0.642] |

#### Desempenho

| Config | Pacotes/s | Pico de fluxos | Pico de memória (MB) | Tempo (s) |
| --- | --- | --- | --- | --- |
| C3 | 109604 | 784740 | 6434.8 | 560.0 |
| Suricata | 329964 | None | 714.8 | 186.0 |
| Zeek | 141114 | None | 4654.3 | 434.9 |

#### Faixa entre as 5 execuções do Suricata (D80)

| classe | repeticoes | TP_min | TP_max | FP_min | FP_max | P_D_min | P_D_max | P_FA_min | P_FA_max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ddos_ldap | 5 | 482 | 482 | 1228 | 1228 | 0.8909 | 0.8909 | 0.5318 | 0.5318 |
| ddos_mssql | 5 | 435 | 435 | 1228 | 1228 | 0.8041 | 0.8041 | 0.5318 | 0.5318 |
| ddos_netbios | 5 | 12 | 12 | 1228 | 1228 | 0.0222 | 0.0222 | 0.5318 | 0.5318 |
| ddos_portmap | 5 | 2 | 2 | 1228 | 1228 | 0.0042 | 0.0042 | 0.5318 | 0.5318 |
| ddos_udp | 5 | 6 | 6 | 1228 | 1228 | 0.0100 | 0.0100 | 0.5318 | 0.5318 |
| ddos_udplag | 5 | 0 | 0 | 1228 | 1228 | 0.0000 | 0.0000 | 0.5318 | 0.5318 |
| synflood | 5 | 153 | 182 | 1228 | 1228 | 0.2828 | 0.3364 | 0.5318 | 0.5318 |

