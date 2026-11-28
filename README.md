# tcp-monitor

Monitor de conexões TCP por autômatos para detecção de intrusão. Implementa e avalia três
monitores cumulativos sobre a **mesma base** de leitura de pcap e montagem de fluxos:

| Configuração | Camadas | Modelo |
| --- | --- | --- |
| C1 | 1 | Autômato finito determinístico (AFD) observador da conexão |
| C2 | 1 + 2 | AFD + autômato temporizado (prazo de handshake τ_hs) |
| C3 | 1 + 2 + 3 | AFD + autômato temporizado + agregador (contadores por servidor) |

A pergunta de pesquisa é qual o poder expressivo mínimo necessário para detectar cada
classe de anomalia (sequência, flags inválidas, temporal, volumétrica) e qual a
probabilidade de detecção alcançável por cada classe, comparando os valores empíricos com
as curvas teóricas do modelo M/G/∞.

> Os resultados esperados do documento de pesquisa são hipóteses, não metas. Nada no
> código é ajustado para reproduzi-los.

## Estado

| Fase | Conteúdo | Estado |
| --- | --- | --- |
| 1 | Ambiente | ✅ |
| 2 | Leitura e fluxos | ✅ |
| 3 | Laboratório (Docker) | ✅ |
| 4 | Camada 1 — AFD | ✅ |
| 5 | Camada 2 — Autômato temporizado | ✅ |
| 6 | Camada 3 — Agregador e calibração | ✅ |
| 7 | Avaliação | ✅ |
| 8 | Validação analítica | ✅ |
| 9 | CIC-IDS2017 e CIC-DDoS2019 (D37) | pipeline completo roda sobre um dia de cada (D75) |
| 10 | Baselines Zeek e Suricata (D41, D77) | ✅ rodados nos três experimentos (D79) |

Limitações reportadas no artigo (decididas pela equipe):

- D52: o `netem` com jitter reordena pacotes de uma mesma conexão, e o T benigno efetivo é
  ≈ 39 ms. Os dados do laboratório ficam como estão.
- D54: as janelas não são independentes, e os intervalos de Wilson por janela subestimam a
  incerteza, sobretudo nas taxas baixas de SYN Flood e na P_FA do agregador.

Também decididas, sem mudanças: D53 (a P_D teórica com a taxa realizada continua junto da
nominal) e D55 (k empírico da calibração com o mesmo W). Ver [DECISIONS.md](DECISIONS.md).

## Instalação

Requer Python ≥ 3.11.

```bash
python -m venv .venv            # ou: uv venv .venv
.venv/bin/pip install -e ".[dev]"        # núcleo + testes
.venv/bin/pip install -e ".[lab,dev]"    # + gerador do laboratório (scapy)
```

## Uso

```bash
tcpmon --help
tcpmon symbols --pcap captura.pcap            # sequência de símbolos de cada fluxo
tcpmon run --config configs/experiments/lab.yaml --camadas 1   # executa C1 e grava results/<run_id>/
tcpmon calibrate --config configs/experiments/lab.yaml --pcap data/lab/calibracao_s43.pcap
tcpmon run --config configs/experiments/lab.yaml --calibracao results/lab/<run_id>-calib/calibration.json   # C3
tcpmon eval --run results/lab/<C1> --run results/lab/<C2> --run results/lab/<C3> --rotulos data/lab/teste_s42_labels.csv
```

`tcpmon eval` gera, na pasta `eval-<data>/`: `metricas.csv` (TP, FN, FP, TN, P_D e P_FA com IC
de Wilson 95%, precisão, F1, latência mediana e p95 por configuração e classe),
`episodios.csv`, `mcnemar.csv` (pares C1×C2, C2×C3, C1×C3 com correção de Holm e ΔP_D com IC
de Newcombe), `falsos_alarmes.csv`, `transicao.csv`, `desempenho.csv`, `inclusao.json` e
`resumo.md`. A inclusão C1 ⊆ C2 é verificada por traço rejeitado e C2 ⊆ C3 por alerta
idêntico (D33); a divergência por janela entre C1 e C2 é reportada à parte.

Tolerância de rótulo (D38): com `avaliacao.tolerancia_rotulo_s` > 0, as janelas em
`[t_inicio − tol, t_inicio)` e `(t_fim, t_fim + tol]` de cada episódio não são positivas nem
benignas, e os alertas delas vão para `transicao.csv` com `tipo_janela = tolerancia`. No
laboratório, a tolerância é 0 (rótulos exatos). `tcpmon eval --tolerancia <s>` sobrescreve o valor
gravado nas execuções. `experiments/run.py` repete a avaliação para cada valor de
`avaliacao.sensibilidade_tolerancia_s`, em `eval-<data>/tolerancia_<s>s/`.

### Validação analítica e reprodução completa

```bash
tcpmon analytic --calibracao results/lab/<run_id>-calib --teste results/lab/<C3>
python experiments/run.py --todos          # gera dados se faltarem, calibra, roda C1/C2/C3, avalia e valida
```

`tcpmon analytic` estima λ̂_L, Ê[T] e â = λ̂_L·Ê[T] na calibração, confere a lei de Little
(média dos retratos × â), o índice de dispersão, o qui-quadrado contra Poisson(â) e o KS dos
intervalos entre SYNs contra a exponencial; ajusta exponencial, log-normal e Weibull a T com
censura em τ_hs; estima λ̂_A de cada SYN Flood pela faixa forjada e compara as curvas teóricas
`P_FA(k) = poisson.sf(k, â)` e `P_D(k) = poisson.sf(k, â + b)` (b = λ_A·τ_hs) com os pontos
empíricos dos retratos estacionários. Grava `analytic.json`, `curvas_roc.csv`,
`pd_vs_taxa.csv` e `figures/` (`roc_<taxa>.png`, `pd_vs_taxa.png`, `retratos_benignos.png`,
`tempo_handshake.png`).

`tcpmon run` grava em `results/<run_id>/` (`run_id` = data, hora e hash curto da
configuração efetiva): `alerts.csv`, `flows.csv`, `counters.json` e `run.json` (configuração
completa, commit Git, τ_hs e sua origem, SHA-256 do pcap, versões das bibliotecas, semente,
pacotes por segundo, pico de fluxos e de memória). τ_hs vem do metadado do laboratório
(`<pcap>.meta.json`) quando existe; senão, de `tau_hs_s`, com a origem de `tau_hs_origem` (D39).

### Baselines Zeek e Suricata

```bash
tcpmon baseline --config configs/experiments/lab.yaml --ferramenta zeek --referencia results/lab/<C3>
tcpmon baseline --config configs/experiments/lab.yaml --ferramenta suricata --referencia results/lab/<C3>
tcpmon eval --run results/lab/<C3> --run results/lab/<zeek> --run results/lab/<suricata> --rotulos data/lab/teste_s42_labels.csv
```

Requer Docker. As imagens (`zeek/zeek:8.0.11` e `jasonish/suricata:8.0.8`, fixadas por digest),
as regras e a conversão ficam no bloco `baselines` de `configs/default.yaml` (D77). O baseline lê
os mesmos quadros da execução de referência do tcpmon: captura em vários arquivos ou com recorte
no tempo é gravada antes num pcap único em `data/baselines/`. Os containers rodam sem rede.

- **Zeek:** scripts `base` mais um script que grava o instante de escrita de cada registro no
  tempo do pcap. Viram alerta as conexões TCP com `conn_state` em S0, REJ, RSTOS0, RSTRH, SH,
  SHR ou OTH, todo o `weird.log` (menos os artefatos de captura) e todo o `notice.log`.
- **Suricata:** configuração padrão da imagem (só a saída muda: `eve.json` só com alertas),
  todo o ET Open e as regras de eventos da imagem. O snapshot do ET Open fica em
  `data/regras/` e o sha256 é conferido antes de cada execução, porque o ET Open não se baixa
  por data.
- **Artefatos de captura:** os eventos de checksum inválido e de pacote truncado (até a camada
  de transporte) ficam fora, por uma lista fixa definida antes da execução (D77).

Os alertas têm `camada = 0`, `motivo` `ZEEK_…` ou `SURICATA_<sid>`, e a janela de `t_evidencia`
na grade da execução de referência. `run.json` grava a versão, o digest da imagem, o hash das
regras, o tempo de parede e o pico de memória anônima do container. A avaliação com a C3 dá o
McNemar C3 × Zeek e C3 × Suricata. A tabela 2×2 de cada par (só C3, só baseline, ambos,
nenhum) é a medida de complementaridade. `experiments/run.py` faz isso quando
`experimento.baselines` está presente, em `eval-<data>/baselines/`.

Para a saída se repetir (D80), o Zeek roda com `-D` (sementes zeradas) e o Suricata com uma
thread de processamento e sem o sorteio do tamanho dos blocos de remontagem. Mesmo assim, cerca
de 1% dos alertas do Suricata muda entre execuções (fim de fluxo pelo relógio da máquina). Por
isso ele roda `baselines.suricata.repeticoes` vezes, e `faixa_repeticoes_suricata.csv` dá o
mínimo e o máximo das métricas entre as repetições.

Primeiros resultados e decisões na D79. A avaliação lê os alertas em fluxo (D78): os
baselines do CIC-DDoS2019 somam 8 milhões de alertas.

### Rótulos dos datasets reais

A agenda oficial de ataques é transcrita pela equipe num CSV, uma linha por episódio, com
horários locais. `tcpmon agenda` converte para `labels.csv` em UTC, o mesmo relógio do pcap
(D38, D58):

```bash
tcpmon agenda --entrada data/cicids2017/agenda.csv --saida data/cicids2017/labels.csv
```

```
episodio,classe,data,inicio,fim,fuso,chave_tipo,chave_valor,ataque_oficial
```

`fuso` aceita nome IANA (`America/Moncton`) ou deslocamento fixo (`-03:00`). Colunas extras
vão para `parametros`. A conversão é literal: nada é ajustado ou descartado, e os problemas
(horário de fim antes do início, episódio duplicado, chave que não é IP) são impressos sem
correção.

As agendas transcritas das páginas oficiais ficam em `configs/rotulos/`
(`cicids2017_agenda.csv`, `cicddos2019_dia1_agenda.csv`; D59) e foram conferidas pela equipe
(D67). Episódios de classes listadas em `avaliacao.classes_fora_da_conta` não são positivos nem
benignos: no CIC-IDS2017, o PortScan com firewall ligado (D64) e as varreduras que não deixaram
pacotes TCP na captura (D68).

Exemplo de saída:

```
fluxo 10.0.0.1:40000-10.0.0.2:80#0  cliente=10.0.0.1:40000  servidor=10.0.0.2:80
  0.000000  C.SYN
  0.010000  S.SYNACK
  0.020000  C.ACK
```

### Laboratório

Gera tráfego benigno e de ataque em containers Docker numa rede **interna** (sem acesso
externo), captura na ponte da rede e grava pcap, rótulos e metadado:

```bash
python lab/generate.py --cenario xmas --semente 42          # ou --scenario/--seed
python lab/generate.py --cenario teste --semente 42         # todos os ataques em sequência (~154 min)
python lab/generate.py --cenario calibracao --semente 43    # só benigno, 15 min
python lab/generate.py --cenario teste --semente 42 --apenas-plano   # só o plano, sem Docker
```

Saída em `data/lab/` (fora do Git): `<cenario>_s<semente>.pcap`, `..._labels.csv`,
`....meta.json` (sysctls do servidor, τ_hs e sua origem, estatísticas da captura, hash do
plano) e `....plano.json`.

| Cenário | Classe | Como é gerado | Chave |
| --- | --- | --- | --- |
| benigno / calibracao | — | Cliente HTTP, chegadas Poisson λ_L = 5/s, netem 50 ± 20 ms | — |
| ack_sem_syn | sequência | ACK sem handshake, 10 pacotes/s por 5 min | origem |
| xmas | flags inválidas | FIN+PSH+URG, 10 pacotes/s por 5 min | origem |
| null | flags inválidas | sem flags, 10 pacotes/s por 5 min | origem |
| handshake_incompleto | temporal | 60 SYNs isolados (75 s entre eles), RST bloqueado; cada SYN é um episódio | origem |
| synflood_baixa / synflood_alta | volumétrica | SYNs forjados de 10.99.0.0/16, Poisson λ_A ∈ {0,02 … 100}/s | servidor |
| varredura_horizontal | volumétrica | SYN na porta 80 de 20 hosts, 10/s por 5 min | origem |

Os parâmetros ficam em `lab/scenarios/*.yaml` (herdam de `_base.yaml`). Requisitos: Docker
com permissão para o usuário; a imagem `tcpmon-lab` é construída automaticamente.

Diagnóstico do atraso efetivo do `netem` (D35, resultado em D52): três variantes de 120 s
(configurado, sem fila filha, sem jitter), com captura na ponte e dentro do cliente ao mesmo
tempo. Saída em `results/diagnostico_netem/<data-hora>/`: `diagnostico.json` e
`diagnostico_netem.png`, com as ECDFs e as referências teóricas.

```bash
python lab/diagnostico_netem.py --semente 44
python lab/diagnostico_netem.py --reanalisar results/diagnostico_netem/<data-hora>   # sem Docker
```

Com jitter, o `netem` reordena pacotes da mesma conexão. O T benigno medido é o menor entre
os atrasos do ACK puro e do segmento de dados seguinte: cerca de 39 ms, e não 50 ms (D52).

### Camada 1 — AFD observador

O AFD modela a conexão como vista pela rede (projeção observável dos estados da RFC 9293):
`INICIAL → SYN_VISTO → SYNACK_VISTO → ESTABELECIDO → FIN_C/FIN_S → FIN_AMBOS`, mais
`FECHADO` e o estado de rejeição ⊥. Qualquer símbolo sem transição leva a ⊥ e emite um único
alerta (`SEM_HANDSHAKE`, `SYNACK_SEM_SYN`, `FLAGS_INVALIDAS`, `ABERTURA_SIMULTANEA`,
`TRANSICAO_INESPERADA`) com `t_evidencia` = timestamp do pacote. A tabela completa está em
`src/tcpmon/monitors/dfa.py`, com um teste por linha em `tests/test_dfa_transicoes.py`.

### Camada 2 — autômato temporizado

Relógio por instância de fluxo, zerado no primeiro `C.SYN` (retransmissões não o zeram).
Com o handshake pendente (`SYN_VISTO`/`SYNACK_VISTO`) vale o invariante x ≤ τ_hs; quando x
atinge τ_hs o fluxo vai para ⊥ com `HANDSHAKE_EXPIRADO` (`t_evidencia` = primeiro SYN,
`t_alerta` = `t_evidencia` + τ_hs). Os prazos ficam numa fila de prioridade disparada pelos
timestamps do pcap; fluxos ainda pendentes no fim da captura ficam `truncado`, sem alerta.
τ_hs = 63 s no padrão Linux (`tcp_synack_retries = 5`, RTO inicial 1 s: 1+2+4+8+16+32).

### Camada 3 — agregador e calibração

Ao fim de cada janela `[t0 + i·W, t0 + (i+1)·W)` o agregador tira um retrato de N_s (handshakes
pendentes) de cada servidor listado em `agregador.servidores` — lista definida antes de qualquer
execução sobre o teste (D36) — e, se N_s > k_s, alerta `AGG_HANDSHAKE_PENDENTE`. O limiar k é por
servidor. Também conta, por
(IP de origem, porta de destino), os IPs de destino distintos dos fluxos iniciados na janela;
acima de k_scan, alerta `AGG_VARREDURA_HORIZONTAL`.

`tcpmon calibrate` roda as camadas 1 e 2 sobre o pcap de calibração (só benigno) e grava em
`calibration.json`: k_s empírico por servidor (menor k com fração dos retratos do servidor com
N_s > k ≤ α), k_scan pelo mesmo critério sobre as contagens de varredura, k analítico por servidor
(menor k com `poisson.sf(k, â_s) ≤ α`, â_s = λ̂_L,s·Ê[T]_s) e as estimativas por servidor. Os experimentos usam o k empírico; o analítico é reportado para comparação.

### Alfabeto

Cada símbolo combina a direção (`C` cliente → servidor, `S` servidor → cliente) com a
classe das flags, ignorando ECE e CWR:

| Classe | Condição |
| --- | --- |
| SYN | Exatamente SYN |
| SYNACK | Exatamente SYN e ACK |
| ACK | ACK ligado; SYN, FIN e RST desligados |
| FIN | FIN e ACK ligados; SYN e RST desligados |
| RST | RST ligado; SYN e FIN desligados |
| INVALIDO | Qualquer outra combinação (NULL, Xmas, SYN+FIN, ...) |

## Configuração

Todo parâmetro numérico vem de YAML (`configs/default.yaml`). Um experimento herda da
configuração padrão e altera só o necessário:

```yaml
base: ../default.yaml
camadas: [1, 2]
janela_s: 5.0
```

Uma captura dividida em vários arquivos é passada como pasta (lida em ordem numérica pelo
sufixo do nome), e `entrada.inicio` / `entrada.fim` recortam um intervalo (D73):

```bash
tcpmon calibrate --config configs/experiments/cicddos2019.yaml --pcap data/pcaps/PCAP-03-11 \
    --inicio "" --fim 2018-11-03T09:42:00-03:00
python experiments/run.py --config configs/experiments/cicids2017.yaml    # segunda → sexta
python experiments/run.py --config configs/experiments/cicddos2019.yaml   # 3/11/2018
```

Chaves para os datasets reais (fase 9):

```yaml
tau_hs_origem: documentacao_dataset   # D39: origem de tau_hs_s gravada em run.json
avaliacao:
  tolerancia_rotulo_s: 60.0           # D38
  sensibilidade_tolerancia_s: [0.0, 300.0]
```

## Testes

```bash
.venv/bin/pytest
```

## Estrutura

```
src/tcpmon/
├── cli.py, config.py
├── io/pcap_reader.py      # dpkt → pacotes normalizados
├── symbols.py             # flags + direção → símbolo
├── flows/key.py           # chave bidirecional e direção
├── flows/table.py         # tabela de fluxos e instâncias
├── engine.py              # base compartilhada: ciclo de vida, eventos, janelas
├── pipeline.py            # execução e gravação de results/<run_id>/
├── alerts.py              # esquema de alertas
├── io/labels.py           # rótulos de episódios
├── monitors/dfa.py        # camada 1
├── monitors/timed.py      # camada 2
├── monitors/aggregator.py # camada 3
├── calibracao.py          # escolha de k e k_scan
├── analytic/model.py      # M/G/∞, P_FA(k), P_D(k), k analítico
├── analytic/validacao.py  # estimativas, testes de aderência, curvas (tcpmon analytic)
├── analytic/figuras.py    # figuras do artigo
├── eval/inclusao.py       # inclusão de alertas entre configurações
├── eval/windows.py        # janelas, rótulos de janela, detecção, latência
├── eval/metrics.py        # métricas e tabelas (tcpmon eval)
└── eval/stats.py          # Wilson, McNemar, Holm, diferença pareada
lab/                       # laboratório Docker (generate.py, cenários, agentes)
experiments/run.py         # reproduz todos os resultados
configs/                   # default.yaml e experimentos
tests/                     # pytest
```

Síntese do projeto e dos resultados para o artigo em
[docs/resultados_alcancados.md](docs/resultados_alcancados.md) (tabelas completas em
[docs/apendice_tabelas.md](docs/apendice_tabelas.md)).

Decisões de implementação não cobertas pelo guia estão em [DECISIONS.md](DECISIONS.md);
histórico de versões em [CHANGELOG.md](CHANGELOG.md).

## Licença

MIT — ver [LICENSE](LICENSE).
