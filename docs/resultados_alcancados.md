# tcpmon: síntese do projeto e dos resultados alcançados

Documento de apoio à seção "Resultados Alcançados" do artigo. Reúne, num só lugar, a concepção, a
implementação, o aparato experimental, as decisões, os resultados (com tempos e custos), os erros
encontrados no caminho, os achados, as limitações e as fontes.

- **Estado:** versão 0.7.1 (2026-11-28), fases 1 a 10 do guia de implementação concluídas.
- **Números:** todos vêm das execuções de `python experiments/run.py --todos` de 2026-11-28
  (pastas em `results/<experimento>/eval-20261128-*`). As tabelas completas, tal como o código as
  grava, estão no [apêndice](apendice_tabelas.md).
- **Referências internas:** `Dnn` remete ao item de [`DECISIONS.md`](../DECISIONS.md). Itens
  marcados **[equipe]** lá foram decididos pela equipe; os demais são decisões de implementação
  registradas para revisão.
- **Convenção:** decimais com vírgula no texto; nas tabelas copiadas da saída, ponto. IC = intervalo
  de confiança de 95% (Wilson para proporções; Newcombe para diferenças pareadas).

---

## Sumário

1. [Concepção](#1-concepção)
2. [Cronologia](#2-cronologia)
3. [Arquitetura e implementação](#3-arquitetura-e-implementação)
4. [Aparato experimental](#4-aparato-experimental)
5. [Resultados](#5-resultados)
6. [Confronto com as hipóteses](#6-confronto-com-as-hipóteses)
7. [Achados](#7-achados)
8. [Erros, problemas e correções durante o projeto](#8-erros-problemas-e-correções-durante-o-projeto)
9. [Limitações](#9-limitações)
10. [Índice das decisões](#10-índice-das-decisões)
11. [Reprodutibilidade](#11-reprodutibilidade)
12. [Fontes](#12-fontes)

---

## 1. Concepção

### 1.1 Pergunta de pesquisa

> Qual é o poder expressivo mínimo necessário para detectar cada classe de anomalia de protocolo, e
> qual a probabilidade de detecção alcançável por cada classe?

Sub-perguntas (documento base de pesquisa, 16/10/2026):

1. Quais anomalias são indetectáveis por construção em cada classe de autômato, e por quê?
2. Qual a forma fechada de P_D e P_FA para os modelos que conseguem detectar cada anomalia?
3. Os valores empíricos medidos convergem para as curvas teóricas derivadas?

Contribuição declarada: caracterizar analítica e empiricamente a probabilidade de detecção de
classes de anomalias de rede em função do poder expressivo do modelo formal, estabelecendo uma
**hierarquia de detectabilidade**. O que diferencia o trabalho de um relatório de IDS é a terceira
sub-pergunta: a validação cruzada entre derivação matemática e experimento.

### 1.2 Hierarquia de detectabilidade (hipótese)

No SYN Flood, cada conexão individual é válida para o AFD: o atacante envia um SYN legítimo e não
completa o handshake. O que caracteriza o ataque é **tempo** (a conexão fica pendente além do prazo)
e **contagem** (muitas conexões pendentes ao mesmo tempo). Daí:

L(AFD) ⊊ L(AT) ⊊ L(AT + contadores)

| Classe de anomalia | Modelo mínimo | Exemplo |
| --- | --- | --- |
| Violação de sequência | AFD | ACK sem SYN prévio |
| Flags inválidas | AFD | Xmas (FIN+PSH+URG), NULL |
| Violação temporal | AT | handshake incompleto além do prazo |
| Violação volumétrica | AT + contadores | SYN Flood, varredura horizontal |
| Violação estatística | fora do escopo | canal encoberto |

Limitação declarada desde a concepção: autômatos temporizados puros (Alur–Dill) têm número finito de
relógios e não contam eventos sobre um domínio ilimitado de fluxos. Detectar SYN Flood exige
estender o modelo com contadores (agregador).

### 1.3 Modelo analítico (M/G/∞)

Conexões legítimas chegam como processo de Poisson de taxa λ_L e ficam pendentes por um tempo
aleatório T. SYNs de ataque chegam com taxa λ_A e ficam pendentes o prazo inteiro τ. O número de
conexões pendentes num servidor é uma fila M/G/∞, cuja distribuição estacionária é Poisson com
média λ·E[S], qualquer que seja a distribuição do tempo de serviço:

- N_L ~ Poisson(a), a = λ_L·E[T]
- N_A ~ Poisson(b), b = λ_A·τ
- P_FA(k) = P(N_L > k) = `poisson.sf(k, a)`
- P_D(k) = P(N_L + N_A > k) = `poisson.sf(k, a + b)`

Casos-limite previstos: AFD tem P_D = 0 para toda anomalia puramente temporal ou volumétrica (é
propriedade do modelo, não estimativa); o AT sem contador tem P_FA = P(T > τ) por fluxo.

### 1.4 Desenho experimental previsto

- **Comparação interna (principal):** AFD (C1), AFD + AT (C2) e AFD + AT + agregador (C3), no
  mesmo código e sobre os mesmos pcaps. A cadeia de inclusão entre os modelos faz da diferença de
  P_D uma evidência causal do poder expressivo.
- **Comparação externa (secundária):** Zeek e Suricata, enquadrada como complementaridade e não
  como competição (cobertura complementar, latência, falsos alarmes, custo).
- **Rigor estatístico:** IC de Wilson, McNemar para classificadores pareados, correção de Holm,
  separação entre significância estatística e relevância prática.

Matriz de resultados esperados (hipótese do documento de pesquisa; confronto na seção 6):

| Classe | AFD | AT | AT + contadores |
| --- | --- | --- | --- |
| ACK sem SYN | ~1,00 | ~1,00 | ~1,00 |
| Xmas / NULL | ~1,00 | ~1,00 | ~1,00 |
| Handshake incompleto isolado | 0,00 | alto | alto |
| SYN Flood alta taxa | 0,00 | alto | ~1,00 |
| SYN Flood baixa taxa | 0,00 | médio | alto |
| Varredura horizontal | 0,00 | baixo | alto |

### 1.5 Guia de implementação (25/11/2026)

O guia transformou a concepção em especificação e fixou sete **regras invioláveis**, que valeram em
todo o projeto:

1. Resultados esperados são hipóteses, não metas. Nada é ajustado para reproduzi-los.
2. A base é única: leitura do pcap, fluxos e normalização são o mesmo código nas três configurações.
3. Parâmetros não são ajustados no teste: τ vem do kernel/RFC; k só da calibração.
4. Tráfego de ataque só em ambiente isolado.
5. Nada de regra inventada em silêncio: todo caso não coberto vai para `DECISIONS.md`.
6. Reprodutibilidade: semente fixa; cada experimento roda do zero com um comando.
7. Rótulos do dataset não são alterados.

Decisões fechadas no guia: processamento offline de pcap; laboratório primeiro e dataset real
depois; unidade de avaliação = janela fixa W (1 s; sensibilidade 5 e 10 s); leitura com dpkt;
τ_hs = 63 s; agregador por IP do servidor; α = 0,01; semente 42. O guia também corrigiu o
documento de pesquisa em dois pontos: o AFD modela a conexão **vista pela rede** (autômato
observador, não a máquina de estados de cada ponta da RFC 9293) e τ_hs = 63 s substitui o valor
ilustrativo de 75 s.

---

## 2. Cronologia

Todo o desenvolvimento ocorreu entre 25 e 28/11/2026, com releases no GitHub a cada módulo.

| Versão | Data | Conteúdo |
| --- | --- | --- |
| v0.1.0 | 25/11 | Fases 1–2: pacote, configuração YAML, leitor de pcap, símbolos, chave de fluxo |
| v0.2.0 | 25/11 | Fase 3: laboratório Docker com gerador reprodutível |
| v0.3.0 | 25/11 | Fases 4–5: camada 1 (AFD) e camada 2 (autômato temporizado) |
| v0.4.0 | 25/11 | Fase 6: agregador e calibração de k |
| v0.5.0 | 26/11 | Fases 7–8: avaliação, estatística e validação analítica; decisões D33–D55 |
| v0.6.0 | 28/11 | Fase 9: CIC-IDS2017 e CIC-DDoS2019 (D56–D76) |
| v0.7.0 | 28/11 | Fase 10: baselines Zeek e Suricata (D77–D79) |
| v0.7.1 | 28/11 | Baselines reprodutíveis (D80) e decisões da equipe pendentes |

Marcos:

- **25/11:** decisões da equipe D1–D3 (parâmetros do laboratório, `netem`, agregador) e D33–D41
  (inclusão por traço, handshake incompleto, diagnóstico de T, servidores monitorados, escopo dos
  datasets, rótulos, τ_hs, calibração, baselines).
- **26/11:** diagnóstico do `netem` (D52); decisões D52–D55 tomadas como limitações.
- **27/11:** levantamento das páginas oficiais dos datasets (D59), download, verificações nos pcaps
  (D63, D68, D69, D74) e primeiros resultados reais (D75).
- **28/11:** recorte de rajada (D76), baselines (D77–D79), reprodutibilidade dos baselines (D80) e
  fechamento de todas as pendências com a equipe.

---

## 3. Arquitetura e implementação

### 3.1 Base única e três configurações

| Configuração | Camadas | Modelo |
| --- | --- | --- |
| C1 | 1 | AFD observador da conexão |
| C2 | 1 + 2 | AFD + autômato temporizado (prazo de handshake τ_hs) |
| C3 | 1 + 2 + 3 | AFD + AT + agregador (contadores por servidor) |

Leitor de pcap, montagem de fluxos, ciclo de vida, fila de eventos e janelas são o mesmo motor
(`src/tcpmon/engine.py`) nas três configurações; só o monitor acoplado muda (regra 2). Os monitores
não leem pcap e o leitor não conhece os monitores.

Tamanho: cerca de 5 050 linhas de Python em `src/`, 496 testes automatizados (`pytest`).

### 3.2 Leitura e fluxos

- pcap e pcapng, enlace Ethernet ou Linux cooked; só TCP sobre IPv4/IPv6. Demais pacotes são
  contados por categoria e descartados (D8).
- Ordem do arquivo, sem reordenar; inversões de timestamp são contadas. Tempo do sistema = timestamp
  do pcap, nunca o relógio da máquina.
- Fragmentos IP não são remontados (D4); checksums não são verificados (D5).
- Chave bidirecional (par menor, par maior), ordem numérica (D6). Cliente = quem enviou o primeiro
  SYN; sem SYN, o remetente do primeiro pacote, com marca `sem_handshake`.
- Carência G = 120 s (0 no laboratório): fluxos sem SYN nos primeiros G segundos são `midstream` e
  ignorados.
- Reuso de porta, lápides (pacotes não-SYN de fluxos removidos são ignorados), remoção por
  inatividade (2×MSL = 120 s em `FIN_AMBOS`/`FECHADO`; 3 600 s nos demais, D20).
- Captura em vários arquivos lida como uma só, em ordem numérica, e recorte no tempo (D73).

### 3.3 Camada 1: AFD observador

Alfabeto: direção (`C` cliente → servidor, `S` servidor → cliente) × classe de flags (SYN, SYNACK,
ACK, FIN, RST, INVALIDO), ignorando ECE e CWR. Estados: `INICIAL`, `SYN_VISTO`, `SYNACK_VISTO`,
`ESTABELECIDO`, `FIN_C`, `FIN_S`, `FIN_AMBOS`, `FECHADO` e o estado de rejeição ⊥ (absorvente). O
monitor consome o traço incrementalmente e alerta uma única vez, na entrada em ⊥ (*runtime
verification*, não *model checking*). Motivos: `SEM_HANDSHAKE`, `SYNACK_SEM_SYN`,
`FLAGS_INVALIDAS`, `ABERTURA_SIMULTANEA` (D3), `TRANSICAO_INESPERADA`. Tabela completa em
`src/tcpmon/monitors/dfa.py`, com um teste por linha.

### 3.4 Camada 2: autômato temporizado

Um relógio por instância de fluxo, zerado no primeiro `C.SYN` (retransmissões não zeram). Com o
handshake pendente (`SYN_VISTO`/`SYNACK_VISTO`), vale o invariante x ≤ τ_hs; ao atingir τ_hs, o
fluxo vai para ⊥ com `HANDSHAKE_EXPIRADO` (`t_evidencia` = primeiro SYN, `t_alerta` =
`t_evidencia` + τ_hs). Prazos em fila de prioridade (`heapq`), disparados pelos timestamps do pcap
antes de cada pacote; fluxos pendentes no fim da captura ficam `truncado`, sem alerta. A guarda
x ≤ τ_hs nas transições de conclusão nunca falha, porque os prazos disparam antes (D27).

**τ_hs = 63 s:** padrão do Linux, `tcp_synack_retries = 5` com RTO inicial de 1 s e *backoff*
exponencial (1 + 2 + 4 + 8 + 16 + 32). No laboratório, a sysctl é lida do container servidor a cada
geração. Nos datasets, os servidores monitorados são Ubuntu (D39, D65).

### 3.5 Camada 3: agregador e calibração

- **Handshakes pendentes:** no fim de cada janela, retrato de N_s (fluxos pendentes) para cada
  servidor da lista `agregador.servidores`, definida antes de qualquer execução sobre o teste (D36).
  Se N_s > k_s, alerta `AGG_HANDSHAKE_PENDENTE`. Decidir por retrato no fim da janela, e não "em
  qualquer instante", é o que torna o empírico comparável à fórmula, que descreve o estado num
  instante.
- **Varredura horizontal:** por (IP de origem, porta de destino), IPs de destino distintos em fluxos
  iniciados na janela; acima de k_scan, `AGG_VARREDURA_HORIZONTAL` (sem modelo analítico).
- **Calibração** (`tcpmon calibrate`, só tráfego benigno, camadas 1 e 2): k_s empírico = menor k tal
  que a fração de retratos do servidor com N_s > k seja ≤ α; k analítico = menor k com
  `poisson.sf(k, â_s)` ≤ α; k_scan pelo mesmo critério empírico. Os experimentos usam o k empírico;
  o analítico é reportado para comparação. k é por servidor (D36), porque juntar servidores com
  taxas diferentes forma uma mistura de Poissons.

### 3.6 Avaliação

- Janelas `[t0 + i·W, t0 + (i+1)·W)`. Janela **positiva** para a classe c se intersecta um episódio
  de c; **detectada** se tem alerta cuja chave casa com a do episódio (IP de origem ou servidor
  alvo); **benigna** se não é positiva nem está nas zonas abaixo; **falso alarme** se benigna com
  qualquer alerta (D44, por isso a P_FA é a mesma para todas as classes de uma configuração).
- **Zona de transição:** janelas em `[t_fim, t_fim + τ_hs]` (exceto a do próprio episódio, D42).
- **Tolerância de rótulo:** ±60 s nos datasets (D38, D56), sensibilidade com 0 e 300 s.
- **Fora da conta:** classes listadas em `avaliacao.classes_fora_da_conta` (D64, D66, D68).
- Precedência: positiva > fora da conta > transição > tolerância.
- Métricas: TP, FN, FP, TN; P_D e P_FA com IC de Wilson; precisão = TP_c/(TP_c + FP); F1; latência =
  `t_alerta` do primeiro alerta que casa − `t_inicio` (mediana e p95, D43); desempenho (pacotes/s,
  pico de fluxos, pico de memória, tempo).
- McNemar por classe entre C1×C2, C2×C3, C1×C3 (exato com < 25 discordâncias; senão qui-quadrado
  com correção de continuidade), Holm sobre a família, ΔP_D com IC de Newcombe pareado (método 10),
  conferido contra tabela publicada (D45).
- **Inclusão entre camadas:** C1 ⊆ C2 por **traço rejeitado** (mesma chave e instante do primeiro
  pacote, `t_alerta` da C2 ≤ da C1; D33, corrigido em D71) e C2 ⊆ C3 por alerta idêntico.
- Leitura dos alertas em fluxo, com resumo por janela (D78), para avaliar milhões de alertas.

### 3.7 Validação analítica

Na calibração: λ̂_L, Ê[T] (do primeiro `C.SYN` até sair do pendente; `truncado` fora), â = λ̂_L·Ê[T],
lei de Little (média dos retratos × â), índice de dispersão, qui-quadrado contra Poisson(â) (D47),
KS dos intervalos entre SYNs contra a exponencial (valor-p aproximado), ajuste de T (exponencial,
log-normal e Weibull, com censura à direita em τ_hs, D49). No teste: λ̂_A por episódio; b = λ_A·τ_hs;
pontos empíricos só no regime estacionário (`t_inicio + τ_hs` a `t_fim`) e só do servidor alvo (D48);
P_D teórica com λ_A nominal e com λ̂_A realizada (D53). Nos datasets, λ̂_A é estimado na captura
(D76).

### 3.8 Baselines (fase 10)

- **Zeek 8.0.11** e **Suricata 8.0.8**, em containers sem rede, fixados por digest, sobre os
  **mesmos quadros** que o tcpmon lê (mesma ordem e recorte).
- Zeek: só scripts `base` + script do projeto que grava o instante de escrita no tempo do pcap
  (`_write_ts`). Viram alerta: conexões TCP com `conn_state` ∈ {S0, REJ, RSTOS0, RSTRH, SH, SHR,
  OTH}, todo o `weird.log` e todo o `notice.log`, menos uma lista fixa de artefatos de captura
  (checksum e truncamento).
- Suricata: configuração padrão da imagem, todo o ET Open (snapshot de 27/11/2026, sha256
  conferido) + regras de eventos da imagem; artefatos excluídos por SID (checksum e truncamento).
- Avaliação pela mesma regra de casamento por chave (não há tabela assinatura → classe). McNemar
  C3 × Zeek e C3 × Suricata, com Holm só nessa família; a tabela 2×2 é a medida de
  complementaridade.
- Reprodutibilidade (D80): Zeek com `-D` (repete byte a byte); Suricata com `--runmode single` e
  sem `stream.reassembly.randomize-chunk-size`. A variação que sobra no Suricata é medida com 5
  repetições (seção 5.7.6).

---

## 4. Aparato experimental

### 4.1 Ambiente

| Item | Valor |
| --- | --- |
| Máquina | Intel Core i7-13620H (16 threads), 15 GB de RAM |
| Sistema | Fedora 45, kernel Linux 7.3.x (7.3.4 no diagnóstico do `netem`; 7.3.6 nos experimentos finais) |
| Python | 3.15.2 (guia exige ≥ 3.11; D10) |
| Bibliotecas | dpkt 1.9.8, numpy 2.5.5, scipy 1.18.1, pandas 3.1.1, statsmodels 0.15.0, matplotlib 3.11.2, PyYAML 6.0.4 |
| Containers | Docker 29.9.3 (CLI, sem `docker compose`; D18) |
| Baselines | Zeek 8.0.11 (`zeek/zeek`), Suricata 8.0.8 (`jasonish/suricata`), ET Open de 27/11/2026 |

### 4.2 Laboratório

Rede Docker `--internal` (sem rota para fora), 10.77.0.0/24: servidor HTTP (10.77.0.10, `listen(511)`,
sysctls padrão: `tcp_synack_retries = 5`, `tcp_syncookies = 1`, `tcp_max_syn_backlog = 1024`),
cliente benigno (10.77.0.20), atacante Scapy (10.77.0.30) e 20 alvos de varredura
(10.77.0.100–119). Captura com `tcpdump` na ponte da rede (equivalente a porta espelhada, snaplen
128; D11), sem descarte pelo kernel.

| Parâmetro | Valor | Origem |
| --- | --- | --- |
| λ_L | 5 conexões/s (Poisson) | D1 [equipe] |
| λ_A | 0,02; 0,05; 0,1; 0,5 (baixa) e 1; 10; 100 (alta) SYN/s | D1 [equipe] |
| Episódio | 5 min (handshake incompleto: 60 SYNs pontuais, 75 s entre eles) | D1, D15, D34 |
| Calibração | 15 min só benigno, semente 43 | D1, D50 |
| Teste | todos os cenários em sequência, semente 42, 9 225 s (~154 min) | D15, D34 |
| Latência | `netem` 50 ± 20 ms (normal) na saída do cliente | D2 [equipe] |
| Faixa forjada | 10.99.0.0/16, rota no servidor via atacante com `ip_forward = 0` | D12 |
| Handshake incompleto | RST de saída do atacante bloqueado com iptables | guia |

| Cenário | Classe | Geração | Chave |
| --- | --- | --- | --- |
| ack_sem_syn | sequência | ACK sem handshake, 10 pacotes/s, 5 min | origem |
| xmas | flags inválidas | FIN+PSH+URG, 10/s, portas 1–1024 | origem |
| null | flags inválidas | sem flags, 10/s | origem |
| handshake_incompleto | temporal | 60 SYNs isolados, RST bloqueado | origem (D34) |
| synflood_baixa/alta | volumétrica | SYNs forjados, Poisson λ_A | servidor |
| varredura_horizontal | volumétrica | SYN na porta 80 de 20 hosts, 10/s | origem |

Cada cenário roda misturado ao tráfego benigno; 60 s de aquecimento e 120 s (> τ_hs) entre
episódios. Reprodutibilidade (D17): a mesma semente gera o mesmo plano (verificável por
`plano_sha256`); o pcap não é idêntico byte a byte entre gerações (temporização do kernel e do
`netem`). As capturas usadas são `teste_s42.pcap` (681 520 pacotes, sha256 `b90a17d8…`) e
`calibracao_s43.pcap` (53 468 pacotes, sha256 `63ab8a85…`).

### 4.3 Datasets reais

**CIC-IDS2017** (D37, D40, D59, D63, D64, D68, D69):

- Calibração: segunda-feira 3/7/2017 (só benigno; 11,7 milhões de pacotes). Teste: sexta-feira
  7/7/2017 (9 997 874 pacotes, 9 191 727 TCP aceitos; `Friday-WorkingHours.pcap`, sha256
  `beff0dcc…`).
- Fuso: UTC−3 (ADT), confirmado pelo primeiro pacote de cada dia (8:42–8:59 local, compatível com
  "started at 9 a.m."; D69). Os cinco dias conferem com os MD5 publicados.
- Servidores monitorados: 192.168.10.50 (web) e 192.168.10.51 (Ubuntu).
- Atacantes externos aparecem atrás do NAT como 172.16.0.1, que não envia nada aos servidores na
  segunda-feira (D63).
- Agenda oficial transcrita (49 episódios; D67, conferida pela equipe) e convertida para UTC com
  tolerância de ±60 s (D38, D58).
- Fora da conta (D64, D68): PortScan com firewall ligado; varreduras que não deixaram pacotes TCP
  na captura interna (`sF`, `sX`, `sN`, `sA`, `sW`, `sP`, `sU`, `sO`, `sL`, `sI`, `b`). Entram como
  varredura só `sS`, `sT`, `sV` e `sR`.

**CIC-DDoS2019**, "First Day" (D59, D61, D69, D74):

- 3/11/2018, 146 arquivos (`PCAP-03-11`, 29 GB), 61 375 640 quadros (18 244 096 TCP). Fuso UTC−3
  (o horário de verão terminou em 4/11/2018).
- Alvo de todos os ataques na captura: 192.168.50.4, a partir de 172.16.0.5 (a página oficial lista
  192.168.50.1, que não aparece no tráfego). 172.16.0.5 também carrega tráfego benigno (NAT).
- Calibração no trecho benigno do próprio dia: 9:18:16 a 9:42:00 (~24 min, até 60 s antes do
  primeiro ataque). Teste: de 9:42:00 até o fim.
- SYN Flood oficial 11:28–17:35; na captura, rajada densa de 11:29 a 11:38 (~9 min, até 25 mil
  SYN/s). Recorte da rajada analisado à parte (D75, D76).
- O pacote baixado primeiro era o "Second Day" (sem o SYN Flood); fica guardado (D69).
- Download mínimo; o formulário com dados pessoais é preenchido pela equipe (D60).

### 4.4 Parâmetros usados nos experimentos

| Parâmetro | Lab W=1 | Lab W=5 | Lab W=10 | CIC-IDS2017 | CIC-DDoS2019 |
| --- | --- | --- | --- | --- | --- |
| W (s) | 1 | 5 | 10 | 1 | 1 |
| τ_hs (s) | 63 (sysctl lida) | 63 | 63 | 63 (`documentacao_dataset`) | 63 |
| G (s) | 0 | 0 | 0 | 120 | 120 |
| α | 0,01 | 0,01 | 0,01 | 0,01 | 0,01 |
| k empírico | 2 | 1 | 1 | 0 e 0 | 0 |
| k analítico | 2 | 2 | 2 | 0 e 0 | 0 |
| k_scan | 1 | 1 | 1 | 17 | 6 |
| Tolerância de rótulo (s) | 0 | 0 | 0 | 60 (0 e 300) | 60 (0 e 300) |
| Janelas completas | 9 228 | 1 845 | 922 | 28 981 | 28 496 |
| Janelas benignas | 1 384 | 191 | 57 | 19 421 | 2 309 |

---

## 5. Resultados

### 5.1 Laboratório, W = 1 s: comparação interna (experimento principal)

P_D por janela [IC de Wilson 95%] (TP/positivas):

| Classe | Modelo mínimo | C1 | C2 | C3 |
| --- | --- | --- | --- | --- |
| ack_sem_syn | AFD | 1,000 [0,987; 1] (301/301) | 1,000 | 1,000 |
| xmas | AFD | 1,000 [0,987; 1] (301/301) | 1,000 | 1,000 |
| null | AFD | 1,000 [0,987; 1] (301/301) | 1,000 | 1,000 |
| handshake_incompleto | AT | **0,000** [0; 0,060] (0/60) | 1,000 [0,940; 1] (60/60) | 1,000 (60/60) |
| synflood_alta | AT + contadores | **0,000** [0; 0,004] (0/903) | 0,898 [0,877; 0,916] (811/903) | 0,999 [0,994; 1] (902/903) |
| synflood_baixa | AT + contadores | **0,000** [0; 0,003] (0/1204) | 0,135 [0,117; 0,156] (163/1204) | 0,597 [0,569; 0,625] (719/1204) |
| varredura_horizontal | AT + contadores | **0,000** [0; 0,013] (0/301) | **0,000** [0; 0,013] (0/301) | 0,997 [0,981; 0,999] (300/301) |

P_FA (janelas benignas): C1 0/1 384 = 0; C2 0/1 384 = 0; C3 3/1 384 = 0,0022 [0,0007; 0,0064], os
três por `AGG_HANDSHAKE_PENDENTE`.

Latência mediana (p95):

| Classe | C1 | C2 | C3 |
| --- | --- | --- | --- |
| ack_sem_syn / xmas / null | 0,03 / 0,03 / 0,02 s | igual | igual |
| handshake_incompleto | — | 63,00 s (63,00) | 63,00 s (63,00) |
| synflood_alta | — | 63,20 s (64,34) | **0,89 s** (1,79) |
| synflood_baixa | — | 74,72 s (116,10) | 46,39 s (77,14) |
| varredura_horizontal | — | — | 0,89 s |

McNemar (Holm), discordâncias sempre unilaterais (nenhuma janela detectada só pela configuração
menos expressiva):

| Classe | C1 × C2 | C2 × C3 | C1 × C3 |
| --- | --- | --- | --- |
| handshake_incompleto | ΔP_D 1,000 [0,915; 1], p_Holm 3,4e−13 | 0 | 1,000 |
| synflood_alta | 0,898 [0,876; 0,916], 1,2e−176 | 0,101 [0,082; 0,122], 5,5e−20 | 0,999 |
| synflood_baixa | 0,135 [0,117; 0,156], 1,0e−35 | 0,462 [0,433; 0,489], 3,1e−121 | 0,597 |
| varredura_horizontal | 0 | 0,997 [0,977; 0,999], 1,5e−65 | 0,997 |
| estruturais (ack, xmas, null) | 0 | 0 | 0 |

**SYN Flood por taxa** (P_D da janela no episódio inteiro de 300 s, incluindo a subida dos primeiros
τ_hs; `episodios.csv`):

| λ_A (SYN/s) | C2 | C3 | Latência C3 |
| --- | --- | --- | --- |
| 0,02 | 0,020 (6/301) | 0,229 (69/301) | 77,9 s |
| 0,05 | 0,030 (9/301) | 0,219 (66/301) | 72,9 s |
| 0,1 | 0,076 (23/301) | 0,944 (284/301) | 19,9 s |
| 0,5 | 0,415 (125/301) | 0,997 (300/301) | 3,9 s |
| 1 | 0,694 (209/301) | 0,997 (300/301) | 1,9 s |
| 10 | 1,000 | 1,000 | 0,9 s |
| 100 | 1,000 | 1,000 | 0,9 s |

**Inclusão C1 ⊆ C2 ⊆ C3:** 0 violações (traço rejeitado e alerta idêntico); 0 de 9 000 alertas da
C1 sem alerta da C2 na mesma janela.

### 5.2 Sensibilidade à janela W

| Métrica | W = 1 s | W = 5 s | W = 10 s |
| --- | --- | --- | --- |
| k empírico (k analítico) | 2 (2) | 1 (2) | 1 (2) |
| Retratos na calibração | 903 | 180 | 90 |
| P_D C2 synflood_alta | 0,898 | 1,000 | 1,000 |
| P_D C2 synflood_baixa | 0,135 | 0,381 | 0,524 |
| P_D C3 synflood_alta | 0,999 | 1,000 | 1,000 |
| P_D C3 synflood_baixa | 0,597 | 0,807 [0,753; 0,852] | 0,815 [0,737; 0,873] |
| P_D C3 varredura | 0,997 | 1,000 | 1,000 |
| P_FA C3 | 0,0022 (3/1384) | 0,0157 (3/191) | 0,0351 (2/57) |
| P_FA teórica no k usado | 0,0011 (k = 2) | 0,0169 (k = 1) | 0,0169 (k = 1) |

As classes estruturais e o handshake incompleto não mudam com W. Com W maior, o k empírico cai de 2
para 1 porque, com 90–180 retratos, o quantil 0,99 fica mal estimado (D55); a P_FA de C3 passa de α,
mas fica de acordo com a teoria para k = 1. Mantido como o guia pede (D55 [equipe]).

### 5.3 Validação analítica no laboratório

Calibração (`calibracao_s43`, 15 min, 4 559 conexões benignas):

| Grandeza | Valor |
| --- | --- |
| λ̂_L | 5,049 conexões/s |
| Ê[T] | 38,72 ms (mediana 38,65; p5 11,35; p95 65,02; máx. 100,2 ms) |
| â = λ̂_L·Ê[T] | 0,1955 |
| Lei de Little: média dos retratos × â | 0,2115 × 0,1955 (903 retratos) |
| Índice de dispersão (var/média) | 0,947 |
| Qui-quadrado contra Poisson(â) | 3,13, gl = 1, p = 0,077 |
| KS dos intervalos entre SYNs × exponencial | D = 0,0127, p ≈ 0,455 (aproximado) |
| Ajuste de T (AIC; menor é melhor) | Weibull −24 076 (forma 2,40) < exponencial −20 527 < log-normal −20 079 |
| P(T > τ_hs) | 0 (nenhum fluxo benigno expirou) |
| k empírico = k analítico | 2 |
| P_FA no teste (k = 2) | empírica 0,0022 [0,0007; 0,0064] × teórica 0,0011 |

Os retratos benignos são compatíveis com Poisson (dispersão ≈ 1, qui-quadrado não rejeita a 5%), e a
lei de Little confere. O T efetivo é ≈ 39 ms, e não os 50 ms do `netem` (ver 7.2 e D52).

**P_D no regime estacionário** (retratos do servidor alvo de `t_inicio + τ_hs` a `t_fim`, 237 por
episódio com W = 1 s, k = 2):

| λ_A | λ̂_A realizada | P_D teórica (λ_A) | P_D teórica (λ̂_A) | P_D empírica [IC] |
| --- | --- | --- | --- | --- |
| 0,02 | 0,023 | 0,180 | 0,234 | 0,278 [0,225; 0,339] |
| 0,05 | 0,030 | 0,650 | 0,346 | 0,257 [0,206; 0,317] |
| 0,1 | 0,077 | 0,957 | 0,877 | 1,000 [0,984; 1] |
| 0,5 | 0,513 | 1,000 | 1,000 | 1,000 [0,984; 1] |
| 1 | 1,11 | 1,000 | 1,000 | 1,000 |
| 10 | 10,12 | 1,000 | 1,000 | 1,000 |
| 100 | 99,4 | 1,000 | 1,000 | 1,000 |

Média dos retratos estacionários × â + b̂ (com λ̂_A): 1,99 × 1,67 (0,02/s); 2,16 × 2,09 (0,05/s);
5,25 × 5,03 (0,1/s); 32,97 × 32,54 (0,5/s); 70,57 × 70,13 (1/s); 635,3 × 637,5 (10/s); 6 258 × 6 262
(100/s). Para 0,05/s, o episódio teve 9 SYNs em vez de ~15 esperados; com a taxa realizada, a
teoria fica mais perto do medido (D53). Com W = 5 e 10 s (k = 1), as P_D empíricas nas taxas
baixas ficam acima da teórica (0,70 e 0,74 contra 0,43 em 0,02/s), com IC largos (47 e 23 retratos).
Figuras: `results/lab*/<C3>/figures/` (`roc_<taxa>.png`, `pd_vs_taxa.png`,
`retratos_benignos.png`, `tempo_handshake.png`).

### 5.4 CIC-IDS2017 (sexta-feira)

P_D [IC] (tolerância de ±60 s):

| Classe | C1 | C2 | C3 |
| --- | --- | --- | --- |
| ddos_loit | 0,536 [0,508; 0,564] | 0,536 | 0,551 [0,523; 0,579] |
| botnet_ares | 0,014 [0,011; 0,018] | 0,025 [0,020; 0,031] | 0,027 [0,022; 0,033] |
| portscan_sS | 0,000 [0; 0,031] | 0,488 [0,400; 0,576] | 0,488 |
| portscan_sT | 0,008 [0,001; 0,045] | 0,686 [0,599; 0,762] | 0,686 |
| portscan_sR | 0,008 | 0,091 [0,052; 0,155] | 0,091 |
| portscan_sV | 0,000 | 0,083 [0,046; 0,145] | 0,083 |

P_FA: C1 0,0228 (442/19 421); C2 0,0387 (751); C3 0,0427 [0,0399; 0,0456] (829). P_FA por servidor
monitorado (qualquer alerta com aquele servidor): ≤ 0,0005; só do agregador: 0,0001 (192.168.10.50)
e 0 (192.168.10.51).

Motivos dos falsos alarmes: `TRANSICAO_INESPERADA` em 440 janelas benignas (sobretudo `SYN_VISTO` +
`C.ACK`, com o SYN-ACK ausente da captura, e `FECHADO` + `S.SYNACK`, retransmissão após o fecho;
D75); `HANDSHAKE_EXPIRADO` em 325; `AGG_VARREDURA_HORIZONTAL` em 117 (C3).

McNemar (Holm): C1 × C2 significativo em `sS` (ΔP_D 0,488), `sT` (0,678), `sR` e `sV` (0,083) e
Botnet (0,011); C2 × C3 significativo só no DDoS LOIT (ΔP_D 0,015, 18 janelas, p_Holm 9e−5); Botnet
C2 × C3 não significativo após Holm (p_Holm 0,094).

Latência C3: DDoS LOIT 38,6 s; varreduras de 3,6 s (`sR`) a 108,5 s (`sS`); Botnet mediana 105,4 s.

Calibração (segunda-feira): 192.168.10.50 com λ̂_L = 0,068/s, Ê[T] = 0,064 s (média puxada por 2
expirações; mediana dos concluídos 0,16 ms), â = 0,0043; lei de Little 0,00432 × 0,00434; dispersão
1,47; KS rejeita a exponencial (D = 0,42). 192.168.10.51 não recebe nenhuma conexão (λ̂_L = 0).
k = 0 nos dois. Não há SYN Flood neste dataset, então não há validação de P_D.

Inclusão: 0 violações (4 080 alertas da C1).

### 5.5 CIC-DDoS2019 ("First Day")

**Episódio oficial do SYN Flood (11:28–17:35, 22 021 janelas):**

| Classe | C1 | C2 | C3 |
| --- | --- | --- | --- |
| synflood | 0,000 [0; 0,000] | 0,022 [0,020; 0,024] | 0,068 [0,064; 0,071] |
| ddos_mssql | 0 | 0 | 0,068 |
| ddos_udplag | 0 | 0 | 0,018 |
| ddos_portmap / ldap / udp / netbios | 0 | 0 (netbios 0,002) | ≤ 0,010 |

**Recorte da rajada (11:29–11:38, 541 janelas; D76):**

| Configuração | P_D [IC] | Latência | Precisão | F1 |
| --- | --- | --- | --- | --- |
| C1 | 0,000 [0; 0,007] | — | — | — |
| C2 | 0,889 [0,860; 0,913] | 80,8 s | 0,871 | 0,880 |
| C3 | **0,967** [0,948; 0,979] | **18,2 s** | 0,846 | 0,903 |

McNemar no recorte: C1 × C2 ΔP_D 0,889; C2 × C3 ΔP_D 0,078 [0,056; 0,103], p_Holm 4,8e−9 (42
janelas só da C3, nenhuma só da C2).

P_FA: C1 0 (0/2 309); C2 0,0307 (71, todos `HANDSHAKE_EXPIRADO` de outros destinos: a P_FA do servidor
monitorado é 0); C3 0,0411 [0,0338; 0,0500] (95), com P_FA do agregador no servidor monitorado
0,0069 [0,0043; 0,0112].

Os ataques UDP (PortMap, NetBIOS, LDAP, MSSQL, UDP, UDP-Lag) não são TCP: P_D ≈ 0 em C1/C2, como
esperado. Os poucos acertos da C3 vêm de alertas do agregador no mesmo servidor alvo, que casam pela
chave.

**Validação analítica:**

| Grandeza | Valor |
| --- | --- |
| Calibração: λ̂_L / Ê[T] / â | 0,086/s / 93 ms / 0,0081 (123 conexões) |
| Lei de Little | 0,0091 × 0,0081 (1 422 retratos) |
| Dispersão / KS | 0,99 / D = 0,060, p ≈ 0,74 |
| k empírico = analítico | 0 |
| P_FA agregador: empírica × teórica | 0,0069 [0,0043; 0,0112] × 0,0081 |
| Episódio oficial: λ̂_A médio | 228 SYN/s → P_D teórica 1 × empírica 0,068 |
| Recorte: λ̂_A | 9 305 SYN/s → P_D teórica 1 × empírica 1,000 [0,992; 1] (477 retratos) |
| Recorte: média dos retratos × â + b | ~362 700 × ~586 200 (62%) |

A P_FA do agregador confere com a teoria nos dados reais. A P_D do episódio oficial não confere
porque o modelo supõe taxa constante e o ataque na captura é uma rajada curta. No recorte, a P_D
confere, mas a média dos pendentes é 62% de â + b. As duas divergências são reportadas como estão
(D76).

Inclusão: 0 violações.

### 5.6 Sensibilidade à tolerância de rótulo

| Experimento | Tolerância | Janelas benignas | P_FA C1 | P_FA C2 | P_FA C3 |
| --- | --- | --- | --- | --- | --- |
| CIC-IDS2017 | 0 s | 19 777 | 0,0228 | 0,0384 | 0,0425 |
| CIC-IDS2017 | 60 s | 19 421 | 0,0228 | 0,0387 | 0,0427 |
| CIC-IDS2017 | 300 s | 17 097 | 0,0222 | 0,0388 | 0,0426 |
| CIC-DDoS2019 | 0 s | 2 728 | 0 | 0,0308 | 0,0422 |
| CIC-DDoS2019 | 60 s | 2 309 | 0 | 0,0307 | 0,0411 |
| CIC-DDoS2019 | 300 s | 237 | 0 | 0,0464 | 0,0759 |

As P_D não mudam com a tolerância (as janelas positivas são as mesmas). A P_FA é estável entre 0 e
60 s; com 300 s no CIC-DDoS2019 restam só 237 janelas benignas e o IC fica largo.

### 5.7 Comparação externa: C3 × Zeek × Suricata

Tabela principal = primeira das 5 execuções do Suricata (D80); faixa entre repetições em 5.7.6.

#### 5.7.1 Laboratório (W = 1 s)

| Classe | C3 | Zeek | Suricata |
| --- | --- | --- | --- |
| ack_sem_syn | 1,000 | 1,000 | 0,000 |
| null | 1,000 | 1,000 | 0,000 |
| xmas | 1,000 | 0,010 | 0,000 |
| handshake_incompleto | 1,000 | 0,000 | 0,000 |
| synflood_alta | 0,999 | 0,001 | 0,175 |
| synflood_baixa | 0,597 | 0,000 | 0,177 |
| varredura_horizontal | 0,997 | 0,000 | 0,000 |
| **P_FA** | **0,0022** | 0,0051 | 0,1980 |

Com W = 5 s: P_FA 0,016 / 0,021 / 0,691; Suricata synflood alta 0,628 e baixa 0,594. Com W = 10 s:
P_FA 0,035 / 0,053 / 0,912; Suricata synflood alta 0,871 e baixa 0,815 (igual à C3; McNemar 16 × 16,
p = 1).

- **Zeek** detecta ACK sem SYN e NULL (P_D = 1; latência ≈ 5 s, o tempo de escrita do `conn.log`),
  mas quase nada de SYN Flood, handshake incompleto, varredura e Xmas. Motivo verificado no
  `conn.log`: SYN Flood com SYN-ACK respondido e handshake incompleto têm histórico `Sh` → estado
  **S1** (33 441 conexões S1), fora dos sete estados da D77; varredura em RSTO (`ShR`); Xmas em
  RSTR (`Fr`); ACK sem SYN (`Ar`) e NULL (`r`) em RSTRH, que está na lista. Decisão da equipe:
  manter os sete estados e reportar (D79).
- **Suricata**: todos os 1 843 alertas são o SID 2210044 ("STREAM Packet with invalid timestamp"),
  em tráfego benigno e de ataque. A P_D de SYN Flood acompanha a P_FA: com W maior, quase toda
  janela tem um desses alertas no servidor alvo. Latência mediana negativa com W = 5 e 10 s
  (−1,0 s e −7,4 s no synflood_alta): a janela positiva começa antes de `t_inicio`, e um alerta
  anterior ao ataque casa. Definição do guia aplicada sem corte (D79 [equipe]).

#### 5.7.2 CIC-IDS2017

| Classe | C3 | Zeek | Suricata |
| --- | --- | --- | --- |
| ddos_loit | 0,551 | **0,932** | 0,241 |
| botnet_ares | 0,027 | 0,052 | **0,245** |
| portscan_sS | 0,488 | 0,504 | 0,008 |
| portscan_sT | 0,686 | 0,702 | 0,017 |
| portscan_sR | 0,091 | 0,240 | 0,008 |
| portscan_sV | 0,083 | 0,223 | 0,000 |
| **P_FA** | **0,0427** | 0,1591 | 0,3204 |

Complementaridade (janelas só C3 / só baseline): DDoS LOIT C3 × Zeek 1 / 458; Botnet C3 × Suricata
51 / 835; varreduras `sS`/`sT` C3 × Zeek 0 / 2 (sem significância após Holm); C3 × Suricata nas
varreduras 58–81 / 0. Alertas mais frequentes do Suricata: 2221036 (HTTP), 2200121 (Ethertype
desconhecido), 2210045/2210046 (stream).

#### 5.7.3 CIC-DDoS2019

| Classe | C3 | Zeek | Suricata |
| --- | --- | --- | --- |
| synflood (episódio oficial) | 0,068 | 0,080 | 0,007 |
| synflood (recorte da rajada) | **0,967** | 0,896 | 0,283 |
| ddos_ldap (UDP) | 0,006 | 0,377 | **0,891** |
| ddos_mssql (UDP) | 0,068 | 0,787 | 0,804 |
| ddos_netbios / portmap / udp / udplag | ≤ 0,018 | 0,06–0,14 | ≤ 0,022 |
| **P_FA** | **0,0411** | 0,1217 | 0,5318 |

No recorte, C3 × Zeek: 485 janelas detectadas pelos dois, **38 só pela C3 e nenhuma só pelo Zeek**
(ΔP_D −0,070 [−0,095; −0,050], p_Holm 1,4e−8). Latência no recorte: C3 18,2 s; Zeek 17,8 s;
Suricata 58,6 s. Nas reflexões UDP os baselines detectam mais; o tcpmon só olha TCP. Alertas mais
frequentes do Suricata: 2200038 ("UDP packet too small", ~910 mil) e 2200070 ("FRAG IPv4
Fragmentation overlap", ~863 mil). Os baselines somam cerca de 8 milhões de alertas.

#### 5.7.4 Resumo de P_FA

| Experimento | C3 | Zeek | Suricata |
| --- | --- | --- | --- |
| Laboratório W = 1 s | 0,002 | 0,005 | 0,198 |
| Laboratório W = 5 s | 0,016 | 0,021 | 0,691 |
| Laboratório W = 10 s | 0,035 | 0,053 | 0,912 |
| CIC-IDS2017 | 0,043 | 0,159 | 0,320 |
| CIC-DDoS2019 | 0,041 | 0,122 | 0,532 |

#### 5.7.5 Leitura de complementaridade

- Só o tcpmon (C2/C3) vê, por construção, o handshake incompleto e o SYN Flood com SYN-ACK
  respondido no laboratório; o Zeek, com a conversão da D77, não vê S1.
- Só os baselines veem as reflexões UDP (fora do escopo do modelo) e parte do tráfego de aplicação
  (Botnet pelo Suricata, DDoS LOIT pelo Zeek).
- Nas varreduras SYN do CIC-IDS2017, C3 e Zeek são estatisticamente indistinguíveis em `sS` e `sT`.
- O tcpmon tem a menor P_FA em todos os experimentos.

#### 5.7.6 Variação entre repetições do Suricata (D80)

Cinco execuções sobre os mesmos quadros, cada uma avaliada com a C3:

| Experimento | O que variou | Faixa |
| --- | --- | --- |
| Laboratório (W = 1, 5, 10 s) | nada | as 5 execuções iguais |
| CIC-IDS2017 | P_FA; Botnet | P_FA 0,3198–0,3204 (FP 6 210–6 222); Botnet P_D 0,243–0,246 |
| CIC-DDoS2019, episódio | SYN Flood | TP 157–186 (P_D 0,007–0,008) |
| CIC-DDoS2019, recorte | SYN Flood | P_D **0,283–0,336** |

Zeek com `-D` repete byte a byte, e a C1–C3 repete byte a byte entre todas as execuções do projeto.

### 5.8 Custo computacional e tempo

**tcpmon** (processo próprio por configuração; pico de memória = `ru_maxrss`):

| Experimento | Config | Pacotes/s | Pico de fluxos | Pico de memória | Tempo |
| --- | --- | --- | --- | --- | --- |
| Lab (682 mil pacotes) | C1 / C2 / C3 | 79,6 / 70,4 / 71,8 mil | 35 222 / 6 957 / 6 957 | 94 / 121 / 122 MB | 8,6 / 9,7 / 9,5 s |
| CIC-IDS2017 (10 milhões) | C1 / C2 / C3 | 72,5 / 76,3 / 71,4 mil | 81 810 / 81 213 / 81 213 | 211 / 218 / 220 MB | 138 / 131 / 140 s |
| CIC-DDoS2019 (61 milhões) | C1 / C2 / C3 | 96,5 / 98,5 / 109,6 mil | 2,91 mi / 0,78 mi / 0,78 mi | 4,1 / 6,4 / 6,4 GB | 636 / 623 / 560 s |

- Na C1, handshakes pendentes ficam até a inatividade (3 600 s, D20): pico de 2,9 milhões de fluxos
  no CIC-DDoS2019. A C2 expira em τ_hs e mantém 0,78 milhão, mas acumula 2,67 milhões de alertas
  em memória (6,4 GB). É o "monitor como alvo" previsto na concepção, medido.
- Calibração: segunda-feira do CIC-IDS2017 (11,7 milhões de pacotes) em 3 min 47 s.

**Baselines** (tempo de parede do container; memória = pico da memória anônima do cgroup, amostrado
a cada 0,5 s; D77):

| Experimento | Zeek | Suricata (1 thread, D80) | Suricata v0.7.0 (várias threads) |
| --- | --- | --- | --- |
| Laboratório | 5,7 s, 324 MB | 18,4–18,9 s, 499–531 MB | 21–25 s, 509 MB |
| CIC-IDS2017 | 96 s, 168 MB | 65–71 s, 844–852 MB | 40–45 s, 1,5–1,7 GB |
| CIC-DDoS2019 | 435 s, 4,65 GB | 186–201 s, 699–737 MB | 98 s, 1,0 GB |

O `memory.peak` do cgroup (inclui cache de arquivo) também é gravado, mas varia muito entre
repetições (1,8 a 6,9 GB no Suricata) e não é a medida reportada (correção na D80).

**Tempo total da reprodução** (`experiments/run.py --todos`, 28/11/2026, 11:38 → 13:25, ~1 h 47 min,
com 5 execuções do Suricata por experimento):

| Experimento | Duração aproximada |
| --- | --- |
| CIC-DDoS2019 | 78 min |
| CIC-IDS2017 | 20 min |
| Laboratório W = 1, 10 e 5 s | ~3 min cada |

A geração das capturas do laboratório é em tempo real: ~154 min para o teste e 15 min para a
calibração (não refeitas nos experimentos finais; reaproveitadas por sha256).

---

## 6. Confronto com as hipóteses

| Classe | Hipótese AFD / AT / AT+cont. | Medido C1 / C2 / C3 (lab, W = 1 s) | Situação |
| --- | --- | --- | --- |
| ACK sem SYN | ~1 / ~1 / ~1 | 1,000 / 1,000 / 1,000 | confirmada |
| Xmas / NULL | ~1 / ~1 / ~1 | 1,000 / 1,000 / 1,000 | confirmada |
| Handshake incompleto | 0 / alto / alto | 0,000 / 1,000 / 1,000 | confirmada |
| SYN Flood alta taxa | 0 / alto / ~1 | 0,000 / 0,898 / 0,999 | confirmada |
| SYN Flood baixa taxa | 0 / médio / alto | 0,000 / 0,135 / 0,597 | parcial: C2 abaixo de "médio"; C3 moderada (0,23 em 0,02–0,05/s; ≥ 0,94 a partir de 0,1/s) |
| Varredura horizontal | 0 / baixo / alto | 0,000 / 0,000 / 0,997 | confirmada (AT "baixo" saiu nulo) |

- **Zeros da C1:** observados em todas as classes temporais e volumétricas, nos três experimentos
  (laboratório, CIC-IDS2017 `sS`/`sV`, CIC-DDoS2019 SYN Flood). Coerentes com a propriedade do
  modelo: cada fluxo de ataque é um traço aceito pelo AFD.
- **Cadeia de inclusão:** 0 violações em todos os experimentos; nos McNemar entre camadas, nenhuma
  janela detectada só pela configuração menos expressiva.
- **Validação analítica (sub-pergunta 3):** confere no laboratório (Poisson, lei de Little, P_FA e
  P_D teóricas × empíricas nas taxas ≥ 0,1/s; nas taxas mais baixas, a diferença é coberta em parte
  pela variação amostral do gerador, D53) e na P_FA do agregador no CIC-DDoS2019. Não confere na P_D
  do episódio oficial do CIC-DDoS2019 (taxa não constante).
- **Comparação externa:** o tcpmon não "vence" os baselines em cobertura geral, como previa o
  documento; os resultados mostram complementaridade (seção 5.7.5) e menor P_FA.

---

## 7. Achados

### 7.1 Sobre os modelos

1. A hierarquia de detectabilidade se manifesta nos dados: cada camada acrescenta detecção só nas
   classes que exigem o poder expressivo dela.
2. O agregador reduz a latência do SYN Flood de ~63 s (prazo da C2) para menos de 1 s nas taxas
   altas, e de 81 s para 18 s na rajada real do CIC-DDoS2019.
3. A C2 já detecta parte do SYN Flood sozinha (0,898 na taxa alta), porque cada SYN expira e alerta
   na janela do seu primeiro SYN; nas taxas baixas, a C2 só detecta as janelas com SYN.
4. A camada 1 é sensível a perdas de pacote na captura: no CIC-IDS2017, 440 janelas benignas com
   `TRANSICAO_INESPERADA` por SYN-ACK ausente ou retransmitido após o fecho (D75).
5. Em rede local, o handshake termina em milissegundos e k = 0 nos datasets reais (â < 0,01); no
   laboratório, o `netem` foi necessário para que â não fosse degenerado (D2).

### 7.2 Sobre o aparato e os dados

1. **`netem` com jitter reordena pacotes da mesma conexão** (D52): o ACK puro e o segmento de dados
   seguinte trocam de ordem em ~50% das conexões, com ou sem fila `pfifo` filha (o que contradiz a
   verificação inicial da D13). O handshake termina no primeiro segmento do cliente com ACK, então
   T = mínimo de dois atrasos independentes: Ê[T] = 38,7–39,5 ms medido contra 39,28 ms teórico
   (normal truncada); sem jitter, T = 50,2 ms (controle).
   A página de manual do `tc-netem` afirma que trocar a fila interna `tfifo` por uma `pfifo`
   evita essa reordenação; neste kernel (7.3.4), a medição com a `pfifo` mostrou que não evita.
   O artigo deve citar a documentação e o resultado contrário medido.
2. **CIC-IDS2017:** as varreduras Xmas, NULL, FIN, ACK e Window não deixaram nenhum pacote na
   captura interna da sexta (D68); as classes estruturais só podem ser avaliadas no laboratório.
3. **CIC-IDS2017:** 210 chaves com a resposta do servidor gravada antes do SYN, com o mesmo
   timestamp ao microssegundo (208 do scanner); viram alertas de camada 1/2 nas janelas do PortScan
   (D72; artefato da captura, não corrigido).
4. **CIC-DDoS2019:** o SYN Flood oficial dura 6 h na agenda, mas na captura dura ~9 min (D75); o
   servidor alvo real (192.168.50.4) difere do documentado (192.168.50.1) (D74); o NAT mistura
   clientes benignos e atacante (172.16.0.5).
5. **CIC-IDS2017:** todos os atacantes externos aparecem como 172.16.0.1 (NAT; D63).

### 7.3 Sobre os baselines

1. O Zeek, convertido pelos estados de `conn.log`, não vê SYN Flood com SYN-ACK respondido (S1),
   varredura (RSTO) nem Xmas (RSTR) (D79).
2. O Suricata gera alertas de stream em tráfego benigno (SID 2210044 no laboratório), o que domina
   sua P_FA e "detecta" SYN Flood por coincidência de janela.
3. O Suricata não tem modo determinístico para pcap: mesmo com uma thread e sem sorteio de blocos,
   ~1% dos alertas muda entre execuções, porque o gerenciador de fluxos encerra fluxos pelo relógio
   da máquina (D80).
4. O Zeek sorteia sementes por processo; com `-D`, a saída se repete byte a byte (D80).

---

## 8. Erros, problemas e correções durante o projeto

Todos registrados em `DECISIONS.md` e `CHANGELOG.md`; nenhum resultado foi ajustado.

| Quando | Problema | Causa | Correção |
| --- | --- | --- | --- |
| v0.3 (fase 5) | Exceção teórica à inclusão C1 ⊆ C2 por alerta idêntico | Fluxo expirado na C2 vira lápide; SYN tardio abre instância só na C2 | Inclusão por traço rejeitado (D26 → D33 [equipe]) |
| v0.4 | Retratos com N_s = 0 de milhares de servidores dominariam a calibração | Retrato de todo servidor que recebeu SYN | Lista de servidores monitorados e k por servidor (D28 → D36 [equipe]) |
| v0.5 | T medido 38,7 ms ≠ 50 ms configurados | Reordenação do `netem` (D52) | Diagnóstico; parâmetros mantidos; limitação |
| v0.5 | Diagnóstico do `netem` comparava duas capturas pós-qdisc | Captura dentro do container vê o egresso depois do qdisc | Medidas a partir da ponte; pareamento por ordem |
| v0.5 | Avisos de tipos mistos ao ler `flows.csv` | pandas inferindo tipos | Leitura como texto |
| v0.5 | `handshake_incompleto` detectado por alerta benigno no mesmo servidor | Chave por servidor | Chave por origem e 60 SYNs (D19 → D34 [equipe]) |
| v0.6 | 209 violações falsas de C1 ⊆ C2 no CIC-IDS2017 | Duas instâncias com o mesmo início; a verificação indexava por (chave, início) e sobrescrevia | Considera todas as instâncias (D71) |
| v0.6 | Recorte da rajada saía vazio | Exigia início no primeiro intervalo; o ataque começa 1 min depois do horário da agenda | Primeira sequência contínua acima do limiar (D76) |
| v0.6 | Pacote do CIC-DDoS2019 errado | O zip baixado era o "Second Day" | Download do "First Day" (D69) |
| v0.6 | C1 com 2 milhões de fluxos e 3,75 GB em 5 min de SYN Flood | Pendentes até a inatividade (D20) | Internação de strings e tuplas (saídas idênticas); limitação |
| v0.7 | Avaliação dos baselines do CIC-DDoS2019 esgotou 15 GB de RAM | 8 milhões de alertas carregados com `detalhe` | Leitura em fluxo com resumo por janela (D78); tabelas idênticas |
| v0.7 | `conn.log` com UDP em S0 virava alerta | Estados do Zeek valem para UDP/ICMP | Só TCP no `conn.log` (D77 [equipe]) |
| v0.7 | Rascunho da D79 com afirmação não verificada sobre estados do Zeek | Texto escrito antes de conferir | Conferido no `conn.log` e corrigido |
| v0.7.1 | Zeek e Suricata não repetiam a saída | Sementes por processo; várias threads; sorteio de blocos; relógio da máquina | `-D`, `runmode single`, `randomize-chunk-size: no`, 5 repetições com faixa (D80 [equipe]) |
| v0.7.1 | `faixa_repeticoes` perdia a classe `null` | pandas lia "null" como ausente | `keep_default_na=False` + teste |
| pós-v0.7.1 | Nota de custo da D80 comparou o `memory.peak` (com cache) em vez da memória anônima | Campo errado | Corrigida nesta versão; a medida da D77 é estável |

Incidentes operacionais (sem efeito nos resultados): uma execução em segundo plano interrompida por
falta de memória (retomada com os mesmos comandos, registrada em `experimento.json`, D78); cota do
`/tmp` (tmpfs) esgotada por saídas de teste; rótulo com caminho errado numa avaliação manual
(refeita).

---

## 9. Limitações

Decididas pela equipe como limitações do artigo:

- **Reordenação no laboratório** (D52): o `netem` com jitter reordena pacotes da mesma conexão; o T
  benigno efetivo é ≈ 39 ms.
- **Dependência entre janelas** (D54): cada SYN de ataque fica pendente τ_hs e aparece em ~63 retratos
  seguidos; os IC de Wilson por janela e o McNemar subestimam a incerteza, sobretudo nas taxas baixas
  e na P_FA do agregador.
- **k empírico com poucos retratos** (D55): com W = 5 e 10 s, k = 1 e P_FA acima de α.
- **Zeek com sete estados** (D79): o artigo reporta que, assim convertido, não vê S1, RSTO e RSTR.
- **Latência sem corte** (D79): valores negativos do Suricata com W = 5 e 10 s.

Do escopo e do modelo:

- Só TCP; ataques UDP ficam fora (CIC-DDoS2019).
- Sem buffer de reordenação: pacotes fora de ordem ou ausentes viram alerta de camada 1.
- Abertura simultânea vai para ⊥ (não suportada; D3).
- Fragmentos IP não remontados (D4) e checksums não verificados (D5): evasão possível.
- Ambiguidade de estado: o monitor infere o estado pela rede (evasão por TTL, sobreposição).
- Servidores fora da lista monitorada não geram alerta do agregador (D36).
- Fora do escopo: intervalo entre retransmissões, TIME-WAIT, tempos de aplicação.
- O modelo analítico supõe taxa de ataque constante (falha no episódio oficial do CIC-DDoS2019).
- Memória: a C1 guarda pendentes até 3 600 s; a C2 acumula alertas (o monitor como alvo).

Dos dados:

- CIC-IDS2017 sem SYN Flood e sem pacotes das varreduras estruturais; atacantes externos com um só
  IP (NAT); 210 respostas gravadas antes do SYN.
- CIC-DDoS2019: rajada de 9 min num episódio de 6 h; alvo diferente do documentado; NAT misturado.
- Rótulos pela agenda oficial com ±60 s de tolerância; os CSVs por fluxo (CICFlowMeter), com
  problemas conhecidos na literatura, não foram usados como rótulo.
- Laboratório: pcap não idêntico byte a byte entre gerações (só o plano é).

Dos baselines:

- Comparação "suja" por natureza (assinaturas e analisadores maduros, regras fora do escopo);
  enquadrada como complementaridade.
- Suricata não determinístico (~1% dos alertas); reportado como faixa.
- Suricata com uma thread (D80) é mais lento que na configuração padrão; o custo reportado é o dessa
  configuração.
- ET Open não se baixa por data; reprodutibilidade pelo snapshot guardado (sha256).

---

## 10. Índice das decisões

| D | Assunto | Status |
| --- | --- | --- |
| D1 | Parâmetros do laboratório (λ_L, grade de λ_A, 5 min, 15 min, sysctls) | equipe |
| D2 | Latência com `netem` 50 ± 20 ms | equipe |
| D3 | Agregador por IP do servidor, α = 0,01, abertura simultânea → ⊥ | equipe |
| D4–D8 | Leitor: fragmentos, checksums, ordem da chave, pcapng, categorias de descarte | implementação |
| D9–D10 | Configuração com herança; Python 3.15 | implementação |
| D11–D18 | Laboratório: captura na ponte, isolamento, `netem`/`pfifo`, backlog, episódios, tempo dos rótulos, reprodutibilidade, orquestração | implementação (D13, D15 decididas) |
| D19 | Chave do handshake incompleto (alterada pela D34) | decidida |
| D20–D27 | Motor: inatividade, midstream, lápides, ordem de eventos, t0, colunas, exceção à inclusão, guarda | implementação |
| D28–D32 | Agregador: servidores dos retratos, campos, varredura, â com vários servidores, camadas na calibração | implementação (D28, D31 substituídas pela D36) |
| D33 | Inclusão por traço rejeitado | equipe |
| D34 | Handshake incompleto com chave por origem e 60 SYNs | equipe |
| D35 | Diagnóstico de T sem mexer no `netem` | equipe |
| D36 | Servidores monitorados e k por servidor | equipe |
| D37 | CIC-IDS2017 + CIC-DDoS2019 | equipe |
| D38 | Rótulos pela agenda oficial, UTC−3, ±60 s | equipe |
| D39 | τ_hs = 63 s nos datasets | equipe |
| D40 | Calibração na segunda-feira | equipe |
| D41 | Baselines Zeek/Suricata, complementaridade | equipe |
| D42–D50 | Avaliação e validação: transição, latência, precisão, McNemar/Newcombe, alertas fora, aderência, ROC, censura, execução | implementação |
| D51 | Detalhes da D36 | implementação |
| D52 | Reordenação no `netem` como limitação | equipe |
| D53 | P_D teórica também com λ̂_A | equipe |
| D54 | Dependência entre janelas como limitação | equipe |
| D55 | k empírico com o mesmo W | equipe |
| D56–D57 | Tolerância de rótulo; origem de τ_hs | implementação |
| D58 | Formato da agenda; uma linha por IP | equipe |
| D59 | Fatos das páginas oficiais | equipe |
| D60 | Download mínimo; formulário pela equipe | equipe |
| D61 | Calibração do CIC-DDoS2019 antes do 1º ataque | equipe |
| D62 | Todos os ataques rotulados | equipe |
| D63 | Atacante externo = 172.16.0.1 | equipe |
| D64 | PortScan com firewall ligado fora da conta | equipe |
| D65 | Sem sensibilidade com Windows Server | equipe |
| D66 | Classes fora da conta | implementação |
| D67 | Agendas conferidas | equipe |
| D68 | Varreduras sem pacotes fora da conta | equipe |
| D69 | "Second Day" baixado por engano; fuso UTC−3 confirmado | equipe |
| D70 | Experimento do CIC-IDS2017 com um comando | implementação |
| D71 | Correção da inclusão por traço | implementação |
| D72 | Resposta gravada antes do SYN | observação |
| D73 | Captura em vários arquivos e recorte | implementação |
| D74 | Verificações no "First Day" | equipe |
| D75 | Primeiros resultados reais | observação |
| D76 | Recorte de rajada e λ̂_A estimado | equipe |
| D77 | Conversão dos baselines | equipe |
| D78 | Avaliação em fluxo | implementação |
| D79 | Resultados dos baselines e três perguntas | equipe |
| D80 | Reprodutibilidade dos baselines | equipe |

---

## 11. Reprodutibilidade

```bash
.venv/bin/pip install -e ".[lab,dev]"
.venv/bin/pytest                                    # 496 testes
python experiments/run.py --todos                   # os cinco experimentos do zero
python experiments/run.py --todos --gerar           # regenera também as capturas do laboratório
```

- Sementes: 42 (teste), 43 (calibração), 44 (diagnóstico do `netem`).
- `run.json` de cada execução grava a configuração completa, o commit Git, τ_hs e sua origem, o
  SHA-256 de cada pcap (e de cada arquivo da captura em vários arquivos), as versões das bibliotecas,
  e para os baselines a imagem por digest e o hash das regras.
- Pcaps: CIC-IDS2017 conferidos com os MD5 publicados; CIC-DDoS2019 com nomes e tamanhos da lista do
  zip (sem MD5 publicado); SHA-256 gravados.
- A C1–C3 repetiu byte a byte em todas as reexecuções do projeto (v0.6.0, v0.7.0, v0.7.1); o Zeek
  com `-D` também; o Suricata é reportado como faixa (D80).
- Dados e resultados ficam fora do Git (`data/`, `results/`).

---

## 12. Fontes

### 12.1 Fontes primárias usadas no projeto

Referências consultadas e usadas pelo projeto, com o ponto em que entram.

- **Datasets:**
  - CIC-IDS2017, página oficial: <https://www.unb.ca/cic/datasets/ids-2017.html> (lida em 27/11/2026;
    D59).
  - CIC-DDoS2019, página oficial: <https://www.unb.ca/cic/datasets/ddos-2019.html> (lida em
    27/11/2026; D59).
- **TCP:** RFC 9293 (máquina de estados); padrão do kernel Linux `net.ipv4.tcp_synack_retries = 5` e
  RTO inicial de 1 s (τ_hs = 63 s; seção 3.4).
- **Windows:** Microsoft, `MSFT_NetTCPSetting` (`InitialRto` padrão = 3000 ms) e "Description of
  Windows TCP features" (KB 224829; não traz o RTO inicial nem as retransmissões do SYN-ACK). Sem
  fonte oficial para o número de retransmissões, a sensibilidade com o Windows saiu (D65).
- **Baselines:** Zeek 8.0.11 e Suricata 8.0.8 (imagens oficiais por digest); Emerging Threats Open
  para Suricata 8.0.8, snapshot de 27/11/2026, sha256 `20881294…` (D77).
- **Não determinismo do Suricata** (D80):
  - [Suricata forum: timemode online com pcap-file-continuous](https://forum.suricata.io/t/should-suricata-set-timemode-online-when-pcap-file-continuous-is-appointed/6119)
  - [Suricata forum: fluxos que não expiram](https://forum.suricata.io/t/suricata-lots-of-flow-never-timeout/6122)
  - [Redmine #5502](https://redmine.openinfosecfoundation.org/issues/5502)
  - [Commit "pcap/file: fix race during pcap processing start"](https://git.morozoff.pro/aiden/suricata/commit/ae4137937e0c5a0f80547be7f9dae08e8768babb)
- **Problemas conhecidos do CIC-IDS2017** (motivo para não usar os CSVs como rótulo; D38): Engelen
  et al. (2021); Lanvin et al. (2022).
- **Estatística:** Wilson (1927), McNemar (1947), correção de continuidade de Edwards (1948), Holm
  (1979), Newcombe (1998, método 10), conferidos contra valores publicados (D45).
- **Software:** dpkt, NumPy, SciPy (incluindo `scipy.stats.CensoredData`), pandas, statsmodels,
  matplotlib, Scapy, tcpdump, `tc netem`, Docker.

### 12.2 Referências bibliográficas

Conferidas em 28/11/2026 (Crossref, páginas dos editores e páginas oficiais), formato ABNT.
**Pendências de conferência** marcadas com ⚠.

**Formalismos e verificação**

- ALUR, R.; DILL, D. L. A theory of timed automata. *Theoretical Computer Science*, v. 126, n. 2,
  p. 183-235, 1994. DOI: 10.1016/0304-3975(94)90010-8.
- LEUCKER, M.; SCHALLHART, C. A brief account of runtime verification. *The Journal of Logic and
  Algebraic Programming*, v. 78, n. 5, p. 293-303, 2009. DOI: 10.1016/j.jlap.2008.08.004.
- SIPSER, M. *Introduction to the theory of computation*. 3. ed. Boston: Cengage Learning, 2013.
  ISBN 978-1-133-18779-0.

**Detecção de intrusão**

- SEKAR, R.; GUPTA, A.; FRULLO, J.; SHANBHAG, T.; TIWARI, A.; YANG, H.; ZHOU, S. Specification-based
  anomaly detection: a new approach for detecting network intrusions. In: ACM CONFERENCE ON COMPUTER
  AND COMMUNICATIONS SECURITY, 9., 2002, Washington, DC. *Proceedings* [...]. New York: ACM, 2002.
  p. 265-274. DOI: 10.1145/586110.586146.
- PAXSON, V. Bro: a system for detecting network intruders in real-time. *Computer Networks*, v. 31,
  n. 23-24, p. 2435-2463, 1999. DOI: 10.1016/S1389-1286(99)00112-7.
- PTACEK, T. H.; NEWSHAM, T. N. *Insertion, evasion, and denial of service: eluding network
  intrusion detection*. [S.l.]: Secure Networks, Inc., jan. 1998. Relatório técnico. Disponível em:
  https://apps.dtic.mil/sti/pdfs/ADA391565.pdf. (sem DOI)

**TCP**

- EDDY, W. (ed.). *RFC 9293: Transmission Control Protocol (TCP)*. [S.l.]: IETF, ago. 2022. (STD 7).
  DOI: 10.17487/RFC9293.
- PAXSON, V.; ALLMAN, M.; CHU, J.; SARGENT, M. *RFC 6298: Computing TCP's Retransmission Timer*.
  [S.l.]: IETF, jun. 2011. DOI: 10.17487/RFC6298. (Regra 2.1: RTO inicial de 1 s.)
- LINUX KERNEL. *IP Sysctl* (`Documentation/networking/ip-sysctl.rst`), entrada
  `tcp_synack_retries`. Disponível em: https://docs.kernel.org/networking/ip-sysctl.html. Texto:
  "Default value is 5, which corresponds to 31seconds till the last retransmission with the current
  initial RTO of 1second. With this the final timeout for a passive TCP connection will happen after
  63seconds." **Fonte direta de τ_hs = 63 s.**
- MICROSOFT. *MSFT_NetTCPSetting class*. Disponível em:
  https://learn.microsoft.com/en-us/windows/win32/fwp/wmi/nettcpipprov/msft-nettcpsetting.
- MICROSOFT. *Description of Windows TCP features* (KB 224829). Disponível em:
  https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/description-tcp-features.

**Datasets**

- SHARAFALDIN, I.; LASHKARI, A. H.; GHORBANI, A. A. Toward generating a new intrusion detection
  dataset and intrusion traffic characterization. In: INTERNATIONAL CONFERENCE ON INFORMATION SYSTEMS
  SECURITY AND PRIVACY (ICISSP), 4., 2018, Portugal. *Proceedings* [...]. [S.l.]: SciTePress, 2018.
  p. 108-116. DOI: 10.5220/0006639801080116. (Citação pedida pela página do CIC-IDS2017; ⚠ cidade
  não conferida.)
- SHARAFALDIN, I.; LASHKARI, A. H.; HAKAK, S.; GHORBANI, A. A. Developing realistic distributed
  denial of service (DDoS) attack dataset and taxonomy. In: INTERNATIONAL CARNAHAN CONFERENCE ON
  SECURITY TECHNOLOGY (ICCST), 53., 2019, Chennai. *Proceedings* [...]. [S.l.]: IEEE, 2019. p. 1-8.
  DOI: 10.1109/CCST.2019.8888419. (A página do CIC-DDoS2019 exige citar o dataset e este artigo em
  qualquer uso.)
- ENGELEN, G.; RIMMER, V.; JOOSEN, W. Troubleshooting an intrusion detection dataset: the CICIDS2017
  case study. In: IEEE SECURITY AND PRIVACY WORKSHOPS (SPW), 2021. *Proceedings* [...]. [S.l.]:
  IEEE, 2021. p. 7-12. DOI: 10.1109/SPW53761.2021.00009.
- LANVIN, M.; GIMENEZ, P.-F.; HAN, Y.; MAJORCZYK, F.; MÉ, L.; TOTEL, É. Errors in the CICIDS2017
  dataset and the significant differences in detection performances it makes. In: KALLEL, S. et al.
  (ed.). *Risks and Security of Internet and Systems: CRiSIS 2022*. Cham: Springer, 2023. p. 18-33.
  (LNCS, v. 13857). DOI: 10.1007/978-3-031-31108-6_2. (O livro é de 2023; o evento, de dez. 2022.)
- CANADIAN INSTITUTE FOR CYBERSECURITY. *Intrusion Detection Evaluation Dataset (CIC-IDS2017)*.
  Disponível em: https://www.unb.ca/cic/datasets/ids-2017.html. Acesso em: 27 nov. 2026.
- CANADIAN INSTITUTE FOR CYBERSECURITY. *DDoS Evaluation Dataset (CIC-DDoS2019)*. Disponível em:
  https://www.unb.ca/cic/datasets/ddos-2019.html. Acesso em: 27 nov. 2026.

**Probabilidade, filas e estatística**

- LITTLE, J. D. C. A proof for the queuing formula: L = λW. *Operations Research*, v. 9, n. 3,
  p. 383-387, 1961. DOI: 10.1287/opre.9.3.383.
- ROSS, S. M. *Introduction to probability models*. 10. ed. Burlington: Academic Press, 2010. Cap. 5.
  (Resultado M/G/∞: número no sistema é Poisson com média λ·E[S]. ⚠ Conferir no livro o exemplo e a
  página.)
- WILSON, E. B. Probable inference, the law of succession, and statistical inference. *Journal of
  the American Statistical Association*, v. 22, n. 158, p. 209-212, 1927.
  DOI: 10.1080/01621459.1927.10502953.
- McNEMAR, Q. Note on the sampling error of the difference between correlated proportions or
  percentages. *Psychometrika*, v. 12, n. 2, p. 153-157, 1947. DOI: 10.1007/BF02295996.
- EDWARDS, A. L. Note on the "correction for continuity" in testing the significance of the
  difference between correlated proportions. *Psychometrika*, v. 13, n. 3, p. 185-187, 1948.
  DOI: 10.1007/BF02289261.
- HOLM, S. A simple sequentially rejective multiple test procedure. *Scandinavian Journal of
  Statistics*, v. 6, n. 2, p. 65-70, 1979. Disponível em: https://www.jstor.org/stable/4615733.
- NEWCOMBE, R. G. Improved confidence intervals for the difference between binomial proportions
  based on paired data. *Statistics in Medicine*, v. 17, n. 22, p. 2635-2650, 1998.
  DOI: 10.1002/(SICI)1097-0258(19981130)17:22<2635::AID-SIM954>3.0.CO;2-C.

**Ferramentas e documentação**

- `tc-netem(8)`, iproute2. Disponível em: https://man7.org/linux/man-pages/man8/tc-netem.8.html.
  Texto: "Packets will also get reordered if jitter is large enough. [...] If you don't want this
  behavior then replace the internal queue discipline tfifo with a simple FIFO queue discipline."
  (Contrariado pela medição da D52; ver 7.2.)
- ZEEK. *base/protocols/conn/main.zeek* (valores de `conn_state`). Disponível em:
  https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html. (Preferir o caminho
  versionado da série 8.0.)
- ZEEK 8.0.11. Opção `-D|--deterministic` ("initialize random seeds to zero"), conforme `zeek --help`
  da imagem `zeek/zeek:8.0.11`. ⚠ Sem página de documentação on-line encontrada; citar a saída do
  comando.
- SURICATA. *Runmodes*. Disponível em: https://docs.suricata.io/en/latest/performance/runmodes.html
  ("the single runmode is the same as the workers mode, however there is only a single packet
  processing thread").
- SURICATA. *suricata.yaml: stream.reassembly* (`randomize-chunk-size`). Disponível em:
  https://docs.suricata.io/en/latest/configuration/suricata-yaml.html. (Preferir o caminho
  versionado da série 8.0.)
- PROOFPOINT. *Emerging Threats Open ruleset*. Disponível em: https://rules.emergingthreats.net/open/.
  Snapshot usado: 27 nov. 2026, sha256 `20881294c5b80f7fc8b9378d6075b66d6980cb869fe75b65e1d43279aab08ca1`.
- SCIPY. *scipy.stats.CensoredData*. Disponível em:
  https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.CensoredData.html.
- DPKT. Disponível em: https://github.com/kbandla/dpkt.

O documento de pesquisa listava várias dessas referências "de memória, a confirmar"; todas as que
estavam lá foram conferidas acima.
