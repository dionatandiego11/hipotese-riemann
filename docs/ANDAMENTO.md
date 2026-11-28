# Registro de andamento da investigação

Estado das etapas do [plano de implementação](../PLANO_IMPLEMENTACAO.md). Última atualização: 19/09/2026.
**Ponto de retomada (resumo para quem continua o trabalho): [ESTADO_ATUAL.md](ESTADO_ATUAL.md).**
**M4 (Etapa 10):** m4-v1 ([PROTOCOLO.md §9](PROTOCOLO.md)) nos zeros 10.001–40.000 e replicação **m4-v2** (§10,
mesmo código e mesmas regras) nos zeros 40.001–70.000, ambos congelados antes da análise. **Auditoria por implementação
independente** em três blocos já analisados: [AUDITORIA_INDEPENDENTE.md](AUDITORIA_INDEPENDENTE.md). Zeros
70.001–100.000 analisados em m4-v3, com R2 acionada e investigada; conclusão conjunta com ressalva em [RELATORIO_CONSOLIDADO.md](RELATORIO_CONSOLIDADO.md) §5 e §9. Não resta faixa reservada nesta tabela.
Protocolo vigente do M3: **m3-v3** ([PROTOCOLO.md §8](PROTOCOLO.md)), congelado em `configs/m3_protocol_v3.lock.json`
(Hann) e `configs/m3_protocol_v3_bh.lock.json` (variante Blackman–Harris). O m3-v2 está preservado em
`configs/m3_protocol.toml` + lock e `archive/code_m3-v2/`. A auditoria que motivou o v3 está em
[ANALISE_RESULTADOS.md](ANALISE_RESULTADOS.md).

## Tabela de acompanhamento

| Etapa | Descrição | Marco | Estado | Última execução | Evidências | Pendências / próximo passo |
|---|---|---|---|---|---|---|
| 0 | Protocolo e pergunta mensurável | M1 | `validado` | 13/09/2026 | `docs/PROTOCOLO.md` (v1 + emendas v2 §7 e v3 §8), `docs/REFERENCIAS.md` | Nenhum dos 10.000 primeiros zeros é intocado (§7.3, §8.4) |
| 1 | Estrutura reproduzível | M1 | `validado` | 13/09/2026 | `pyproject.toml`, `requirements.txt`, CLI, manifestos com hashes; cópia dos fontes em `results/<run>/code/` | Sem Git; instalação em ambiente limpo não repetida |
| 2 | Obter e auditar os zeros | M1 | `validado` | 13/09/2026 | `data/raw/zeros1` (SHA-256 `3436c916…`); manifestos e validações `odlyzko_zeros1_first{10000,40000,70000}` (máx. \|erro\| ≤ 2,50·10⁻⁹); `data/processed/validation/odlyzko_zeros1_first10000.json` (critério \|erro\| ≤ 3·10⁻⁹, máx. 2,50·10⁻⁹, vinculado ao SHA do CSV) | Faixa final analisada em m4-v3; todos os 100.000 zeros utilizados. Registros antigos `data_manifest.json`/`data_validation.json` preservados |
| 3 | Controles | M1 | `validado` | 13/09/2026 | `controls.py`; testes; M1 em `run_20260913_135613_m2_main` | GUE corrigido em 13/09 (ver log) |
| 4 | Unfolding e espaçamentos | M2 | `validado` | 13/09/2026 | `run_20260913_135613_m2_main`: `tables/m2_*_spacing_cdf.csv`, `figures/m2_*.png` | Comparação CUE executada como análise secundária em m4; limitações no relatório consolidado |
| 5 | Correlação de pares | M2 | `validado` | 13/09/2026 | idem, `tables/m2_*_pair_correlation.csv` | — |
| 6 | Spectral form factor | M2 | `validado` | 13/09/2026 | idem, `tables/m2_*_form_factor.csv` | Termo total (sem subtração) não é salvo nas tabelas M2 |
| 7 | Densidade média e transformada | M3 | `validado` | 13/09/2026 | `periods.py`; `block_metrics.json`; Hann e Blackman–Harris executadas (m3-v3) | Densidade θ executada só como diagnóstico do termo suave, não na cadeia completa |
| 8 | Detecção sem catálogo | M3 | `validado` | 13/09/2026 | m3-v3: `blind_peaks.csv`, `freeze.json`, `nulls.npz` (conjuntos σ/limiar/escore independentes) | Inversão harmônica: `não executado`. Linhas limítrofes à resolução Monte Carlo do limiar (ver M3) |
| 9 | Comparação com primos e nulos | M3 | `validado` | 13/09/2026 | m3-v3: `arithmetic_matches.csv` com 3 variantes de estimador; `results/analysis_20260913_v3_comparacao/` | Todos os blocos já consultados: sem teste confirmatório até a Etapa 10 |
| 10 | Ampliação, anomalias, robustez | M4 | `validado` (m4-v1, m4-v2, m4-v3 concluídos; R2 de m4-v3 acionada e investigada) | 14/09/2026 | m4-v1, m4-v2, m4-v3; `results/analysis_m4_v1_v2_comparacao/`, `results/m4_v3_joint/` | Implementação por outra pessoa ou linguagem; densidade θ na cadeia completa; inversão harmônica; S4 a corrigir em versão futura do plano |
| 11 | Fórmulas de traço e classes de operadores | M4 | `em execução` | 19/09/2026 | [ETAPA11_PLANO.md](ETAPA11_PLANO.md); matriz [ETAPA11_MATRIZ_OPERADORES.md](ETAPA11_MATRIZ_OPERADORES.md) com `etapa11_matriz_operadores.csv` e `etapa11_evidencias.csv` (27 entradas sustentam decisão); fontes em [ETAPA11_PENDENCIAS_FONTES.md](ETAPA11_PENDENCIAS_FONTES.md); 11.3b encerrada ([ETAPA11_3B_ENCERRAMENTO.md](ETAPA11_3B_ENCERRAMENTO.md)); controles da 11.6 em `results/etapa11_6_controles/` | 1 pendência de conferência na matriz (K7 M4); 11.5 não iniciada; 11.6: controle Dirichlet com declaração e D1 prontas, falta código e execução; controles dinâmico e aritmético dependem de dados. Resumo em [ESTADO_ATUAL.md](ESTADO_ATUAL.md). Texto anterior desta linha preservado no log (19/09/2026) |
| 12 | Busca limitada por candidatos | M5 | `pendente` | — | — | Aguarda M4 |
| 13 | Relatório final e limites de Hilbert–Pólya | M5 | `pendente` | — | — | Aguarda Etapas 10–12 |

## Execuções válidas

| Execução | Conteúdo | Duração | Comando |
|---|---|---|---|
| `run_20260913_022651_m2_pilot` | M1 + M2, 1.000 zeros, B=19 (depuração; **antes** da correção do GUE — superada) | 9 s | `run --config configs/pilot.toml --milestone M2 --workers 4` |
| `run_20260913_023918_m3_pilot-dev-val` | M3 m3-v2 (superada: decisão assimétrica) | 6,6 min | protocolo v2 |
| `run_20260913_024706_m3_holdout-full` | M3 m3-v2 congelado (superada) | 18,2 min | protocolo v2 |
| **`run_20260913_130157_m3_pilot-dev-val`** | M3 m3-v3 Hann, blocos abertos | 5,9 min | `m3 --config configs/m3_protocol_v3.toml --blocks pilot,dev,val --workers 4` |
| **`run_20260913_130758_m3_holdout-full`** | M3 m3-v3 Hann congelado | 20,1 min | `m3 --config configs/m3_protocol_v3.toml --blocks holdout,full --workers 4` |
| **`run_20260913_132814_m3_pilot-dev-val-holdout-full`** | M3 m3-v3 Blackman–Harris (robustez) | 27,7 min | `m3 --config configs/m3_protocol_v3_bh.toml --blocks pilot,dev,val,holdout,full --workers 4` |
| **`run_20260913_135613_m2_main`** | M1 + M2, teste simétrico, B = 199 | 16,6 min | `run --config configs/main.toml --milestone M2 --workers 4` |
| `run_20260913_023024_m2_main` | M1 + M2, B = 99, teste de envelope não simétrico (superada) | 13 min | — |
| `results/analysis_20260913_v3_comparacao/` | Comparação descritiva v2 × v3 × janelas; incerteza Monte Carlo do limiar | < 1 min | `python results/analysis_20260913_v3_comparacao/compare_v2_v3_windows.py` |
| `results/audit_20260913_resultados/` | Auditoria independente (autoria do usuário) | — | ver ANALISE_RESULTADOS.md §6 |
| **`run_20260913_144429_m3_b01-…-b10`** | **M4 m4-v1 primária** (Hann, 9.999 + 9.999), zeros 10.001–40.000 | 55 min | `m3 --config configs/m4_v1.toml --blocks b01,…,b10 --workers 4` |
| **`run_20260913_154009_m3_b01-…-b10`** | M4 m4-v1 robustez Blackman–Harris (999 + 999) | 29 min | `m3 --config configs/m4_v1_bh.toml --blocks b01,…,b10 --workers 4` |
| **`run_20260913_160910_m2_m4_v1_m2`** | M4 m4-v1 C3 (B = 999) + CUE secundária | 71 min | `run --config configs/m4_v1_m2.toml --milestone M2 --workers 4` |
| **`run_20260913_173045_m3_c01-…-c10`** | **M4 m4-v2 primária** (replicação), zeros 40.001–70.000 | 50 min | `m3 --config configs/m4_v2.toml --blocks c01,…,c10 --workers 4` |
| **`run_20260913_182040_m3_c01-…-c10`** | M4 m4-v2 robustez Blackman–Harris | 26 min | `m3 --config configs/m4_v2_bh.toml --blocks c01,…,c10 --workers 4` |
| **`run_20260913_184711_m2_m4_v2_m2`** | M4 m4-v2 C3 + CUE secundária | 85 min | `run --config configs/m4_v2_m2.toml --milestone M2 --workers 4` |
| `results/analysis_m4_v1_v2_comparacao/` | Comparação m4-v1 × m4-v2 (lista fixada em §10.3) | < 1 min | `python results/analysis_m4_v1_v2_comparacao/compare_m4_v1_v2.py` |
| **`results/independent_audit_20260913/`** | Implementação independente (`independent/`) nos blocos 10.001–13.000, 22.001–25.000 e 67.001–70.000; comparação e diagnóstico | 30 min | ver AUDITORIA_INDEPENDENTE.md §8 |

Memória: processo principal ≤ 304 MB; maior processo filho ≤ 153 MB. O pico agregado dos 4 processos não foi medido.
Máquina: 4 CPUs, Python 3.12.3, NumPy 2.5.3, SciPy 1.18.1.

### Execuções invalidadas (preservadas, não usar)

`run_20260913_015541_m1_pilot`, `run_20260913_015559_m2_main`, `run_20260913_015755_m3_pilot`,
`run_20260913_015812_m3_pilot`, `run_20260913_015847_m3_pilot`, `run_20260913_015928_m3_main` (interrompida).
Motivos: GUE com normalização errada, quadratura com aliasing, FWHM errada, ruído estimado nos próprios zeros e
relatórios com afirmações fixas no template, independentes das medições (PROTOCOLO §7.1). As três execuções M3 piloto
sem `manifest.json` foram interrompidas ou parciais.

## Resultados medidos

### M2 — estatística local (`run_20260913_135613_m2_main`, teste de posto simétrico, B = 199)

| Bloco | Var(s) zeros | Envelope GUE 95% de Var(s) | p GUE: CDF / R₂ / K_c | p Poisson (CDF) |
|---|---|---|---|---|
| pilot 1–1000 | 0,1445 | 0,164–0,194 | 0,005 / 0,865 / 0,005 | 0,005 |
| dev 1001–4000 | 0,1530 | 0,171–0,189 | 0,005 / 0,405 / 0,005 | 0,005 |
| val 4001–7000 | 0,1560 | 0,169–0,188 | 0,005 / 0,255 / 0,005 | 0,005 |
| holdout 7001–10000 | 0,1569 | 0,170–0,189 | 0,005 / 0,095 / 0,005 | 0,005 |
| full 1–10000 | 0,1542 | 0,176–0,185 | 0,005 / 0,025 / 0,005 | 0,005 |

p = 0,005 é a resolução com B = 199. A calibração do teste simétrico sob permutabilidade é verificada em
`tests/test_protocol_v3.py`.

- **B:** CDF dos espaçamentos incompatível com Poisson e com o GUE finito usado (níveis centrais, unfolding pelo
  semicírculo) em todos os blocos. A variância dos espaçamentos dos zeros fica abaixo do envelope GUE e cresce com
  a altura. Isso estabelece menor dispersão local, mas não, sozinho, rigidez de longo alcance.
- **B:** R₂ compatível com o envelope GUE nos blocos de 3.000 zeros. `full`, com 10.000 zeros e p = 0,025, está
  próximo do limite; com B = 199, o valor tem resolução limitada.
- **Hipótese não testada:** correções de altura finita (Bogomolny et al. 2006), que usam **CUE** de dimensão efetiva
  N_eff ≈ 1,5–1,7 nesta faixa. O M2 não é refutação de conjectura assintótica: o nulo é um ensemble finito
  específico e as alturas são baixas.
- **Heurística (D):** o pico de K_c em τ = 1 coincide com a pequena variância medida de N̄(γₙ) − (n − ½)
  (0,067–0,089). A explicação via S(t) não está demonstrada (PROTOCOLO §8.5).

### M3 — espectroscopia inversa (protocolo m3-v3)

Decisão em z na malha para zeros, controles e sintéticos. σ, limiar e escore com 200, 999 e 999 realizações
independentes do nulo de permutação de espaçamentos. **Todos os blocos já tinham sido consultados.**

| Bloco | Detecções Hann v2 → **v3** | Blackman–Harris v3 | Comuns às três | Candidatos na faixa MC do limiar (Hann v3) | p global S (B_escore = 999) | Fração do conjunto-escore acima do limiar |
|---|---|---|---|---|---|---|
| pilot | 18 → **18** | 14 | 14 | 0 | 0,001 | 0,050 |
| dev | 38 → **37** (perde 139) | 29 | 29 | 2 | 0,001 | 0,054 |
| val | 36 → **35** (perde 131) | 27 | 27 | 1 | 0,001 | 0,038 |
| holdout | 36 → **35** (perde 131) | 29 | 29 | 3 | 0,001 | 0,051 |
| full | 41 → **41** | 41 | 41 | 0 | 0,001 | 0,053 |

Em todas as execuções v3 (Hann e BH): nenhuma detecção sem correspondente r log p; recuperação 1,000 entre linhas
previstas detectáveis; nenhuma detecção de linha prevista indetectável. As detecções BH são sempre um subconjunto das
detecções Hann, e as perdas são primos fracos (101–137) e 2³, 5², coerente com o ganho menor
W(0) = 0,359L e o lóbulo principal mais largo.

- **B (detecção sem catálogo):** o conjunto detectado é robusto em `full` (41 linhas iguais nas três execuções). Nos
  blocos de 3.000 zeros, a contagem depende da janela (Hann 35–37, BH 27–29) e, nas linhas limítrofes, da resolução
  Monte Carlo do limiar. Bootstrap dos 999 máximos nulos: intervalo 95% do limiar com largura ≈ 0,07–0,12 em z.
  Exemplo: `log 131` no holdout tem z = 3,295, dentro do intervalo [3,272; 3,395]. A mudança de 36 para 35 veio da
  correção da estatística (z na malha 3,2952 < z refinado 3,3008) e também de outro limiar sorteado (3,2915 em v2,
  3,3143 em v3). Com B = 999, a linha é **inconclusiva quanto à detecção significativa**.
- **B (medição direcionada, não cega):** mediana de |razão − 1| por estimador, nas linhas resolvidas e detectáveis:

  | Bloco | Hann `band_conjugate` | Hann `band_no_conjugate` | Hann `centers_conjugate` | BH `band_conjugate` | Sensibilidade ±3·10⁻⁹ Hann / BH |
  |---|---|---|---|---|---|
  | dev | 5,4·10⁻¹⁰ | 5,4·10⁻¹⁰ | 7,6·10⁻¹⁰ | 3,3·10⁻⁸ | 7,9·10⁻¹⁰ / 4,1·10⁻⁸ |
  | val | 3,9·10⁻¹⁰ | 3,8·10⁻¹⁰ | 2,5·10⁻⁹ | 3,9·10⁻⁸ | 8,4·10⁻¹⁰ / 3,7·10⁻⁸ |
  | holdout | 5,1·10⁻¹⁰ | 5,2·10⁻¹⁰ | 4,3·10⁻⁹ | 3,7·10⁻⁸ | 9,1·10⁻¹⁰ / 3,5·10⁻⁸ |
  | full | 1,9·10⁻¹⁰ | 1,9·10⁻¹⁰ | 2,5·10⁻¹⁰ | 1,6·10⁻⁸ | 4,9·10⁻¹⁰ / 9,5·10⁻⁹ |

  Entre janelas, para as mesmas 47 linhas, a diferença de razão tem mediana 2–6·10⁻⁸ e máximo 7·10⁻⁷. **Correção
  de afirmação anterior:** não se sustenta que a concordância seja "limitada pela precisão da tabela". Janela,
  amostragem e modelo do ajuste mudam a razão em até ~10⁻⁶. O que se sustenta: com cada estimador, o desvio
  mediano é da ordem da sensibilidade desse estimador a perturbações de ±3·10⁻⁹. Isso não é intervalo de confiança.
- **Fase:** R = 1,000 (alinhamento) e Q = 1,000 (sinal absoluto), com p = 0,001 contra o controle de fase em todos os
  blocos. O ajuste direcionado reproduz o sinal negativo dos coeficientes, inclusive nas repetições.
- **Classificação:** concordância com −log p/(π p^{r/2}) é **B**. A identificação exata com Guinand–Weil está
  pendente de enunciado com hipóteses (§8.5). Não houve reconstrução de dinâmica, trajetórias ou Hamiltoniano, nem
  achado classificado como **C**.

### M4 — primeira faixa nova: zeros 10.001–40.000 (protocolo m4-v1, pré-registrado e congelado)

Dez blocos de 3.000 zeros, alturas 9.879–33.190, L ≈ 2.200–2.520. As três conclusões têm critérios próprios
(PROTOCOLO §9.3); Holm entre os 10 blocos; blocos contíguos não são independentes.

**C1 — Recuperação de frequências (detecção sem catálogo). Critério pré-registrado: replicado em 10/10 blocos.**

| Bloco | Faixa inconclusiva do limiar | Detecções | Inconclusivos | Com correspondência | Sem correspondência no catálogo | p(S) (Holm) | Claramente detectáveis | Recuperação entre elas |
|---|---|---|---|---|---|---|---|---|
| b01 | [3,307; 3,336] | 34 | 0 | 34 | 0 | 1·10⁻⁴ (0,001) | 16 | 1,000 |
| b02 | [3,300; 3,324] | 34 | 0 | 34 | 0 | 1·10⁻⁴ (0,001) | 16 | 1,000 |
| b03 | [3,292; 3,316] | 34 | 1 (log 131) | 34 | 0 | 1·10⁻⁴ (0,001) | 16 | 1,000 |
| b04 | [3,276; 3,306] | 34 | 0 | 34 | 0 | 1·10⁻⁴ (0,001) | 16 | 1,000 |
| b05 | [3,283; 3,313] | 34 | 1 (log 131) | 34 | 0 | 1·10⁻⁴ (0,001) | 16 | 1,000 |
| b06 | [3,267; 3,297] | 35 | 0 | 35 | 0 | 1·10⁻⁴ (0,001) | 16 | 1,000 |
| b07 | [3,263; 3,288] | 34 | 0 | 34 | 0 | 1·10⁻⁴ (0,001) | 16 | 1,000 |
| b08 | [3,276; 3,306] | 33 | 1 (5²) | 33 | 0 | 1·10⁻⁴ (0,001) | 16 | 1,000 |
| b09 | [3,275; 3,300] | 34 | 0 | 34 | 0 | 1·10⁻⁴ (0,001) | 16 | 1,000 |
| b10 | [3,259; 3,292] | 35 | 0 | 35 | 0 | 1·10⁻⁴ (0,001) | 16 | 1,000 |

- Nenhum bloco com detecção sem correspondência no catálogo (máximo pré-registrado: 2). As mesmas 33 linhas r log p
  são detectadas nos 10 blocos. 5² é detectada em 9 blocos e inconclusiva em b08. log 131 é detectada em 2 blocos e
  inconclusiva quanto à detecção significativa em 2 (b03, b05).
- Verificação do limiar no conjunto-escore independente: a fração de máximos nulos acima do limite superior foi
  0,042–0,051 (α = 0,05). No nulo shuffle, S nulo máximo = 1 em todos os blocos.
- p(S) está no piso de resolução 1/(B+1) = 10⁻⁴. Mede incompatibilidade com o nulo de permutação de espaçamentos,
  não a probabilidade de uma interpretação física.
- Limite do critério: "claramente detectáveis" (z previsto ≥ 1,5 × limite superior) são 16 das 47 linhas por
  bloco. As outras 17–19 detecções não entram no critério de recuperação.
- Nulo GUE (secundário, 199 realizações): 23–29 detecções e 2–6 inconclusivas por bloco.

**C2 — Concordância de coeficientes (medição direcionada, não cega; Hann `band_conjugate`). Critério pré-registrado:
replicado em 10/10 blocos.**

- Em cada bloco, as 16 linhas elegíveis (resolvidas e claramente detectáveis) têm |razão − 1| ≤ 10⁻⁶: fração 1,000.
  O máximo entre elegíveis foi 4,9·10⁻¹⁰–2,6·10⁻⁹. Mediana sobre as linhas detectáveis: 1,7–3,9·10⁻¹⁰.
- Sinal e fase: Q = 1,000 e R = 1,000 em todos os blocos. p(Q) = 0,001 é o piso com 999 realizações; com Holm,
  0,010. O critério passa exatamente na resolução do controle de fase.
- Fora do critério: considerando as 47 linhas, o máximo de |razão − 1| chega a 1,63·10⁻⁶ (b08, linha fraca). As
  variantes de estimador diferem em até 1,0·10⁻⁸ nas elegíveis. Sensibilidade a ±3·10⁻⁹: mediana 5,8–7,9·10⁻¹⁰.

**Robustez Blackman–Harris (999 + 999; não seleciona resultados).** 25–28 detecções por bloco, sempre subconjunto das
detecções Hann, e nenhuma sem correspondência no catálogo. C1 e C2 também passam 10/10 com os critérios aplicados a
essa janela. Hann × BH: diferença de razão ≤ 1,4·10⁻⁷ nas linhas elegíveis; mediana 4–8·10⁻⁸ e máximo 1,7·10⁻⁶
nas 47 linhas.

**C3 — Compatibilidade estatística local (`run_20260913_160910_m2_m4_v1_m2`, 999 realizações, Holm por
estatística entre blocos; menor p ajustado atingível 0,01).**

| Referência / estatística | Blocos rejeitados (de 10) |
|---|---|
| GUE finito — CDF de espaçamentos | **10** (todos no piso 0,01) |
| GUE finito — R₂ | 1 (b02; demais p Holm 0,38–0,71) |
| GUE finito — K_c | **10** |
| Poisson — CDF, R₂, K_c | 10, 10, 10 |

- A tendência pré-registrada (CDF-GUE rejeitada em ≥ 8/10) **replica** a dos blocos 1–10.000.
- Var(s) dos zeros: 0,158–0,162, crescendo lentamente com a altura e ainda abaixo do envelope GUE (0,170–0,190).
- Nenhum veredito de "compatível" é emitido. R₂ não rejeitado em 9 blocos significa apenas ausência de rejeição com
  esse estimador e esse B.

**Secundária CUE (Bogomolny et al. 2006; descritiva, fora do domínio validado, N_eff = 1,72–1,97).**

- Em todos os blocos, a CDF corrigida fica mais próxima da empírica do que o limite. Distância RMS 0,0060–0,0080
  contra 0,0078–0,0096, mas ainda 2–3 vezes a escala de ruído amostral do ensemble GUE (0,0029).
- A correção vai na direção certa, mas **superestima** a redução de variância: predita 0,141–0,148, medida
  0,158–0,162, limite 0,180. Isso coincide com o observado antes do congelamento nos dados antigos.
- É compatível com a expansão ser inadequada em N_eff ≈ 2 (erro truncado 14–42% da correção em N = 2–3). Não é
  teste da conjectura na região de validade da fonte.

**O que sustenta e o que não sustenta.** Sustenta, como resultado numérico (B), que a transformada das ordenadas
recupera, sem catálogo, as mesmas frequências r log p em toda a faixa 10.001–40.000, com coeficientes e sinais
concordantes com −log p/(π p^{r/2}) nas linhas fortes. Sustenta também que a distribuição local difere tanto de
Poisson quanto do GUE finito de 3.000 níveis. Não sustenta reconstrução de dinâmica, trajetórias ou Hamiltoniano,
nem novidade (C). A faixa 10.001–40.000 foi analisada uma vez sob protocolo congelado; a confirmação independente
fica para 40.001–100.000.

### M4 — replicação m4-v2: zeros 40.001–70.000 (mesmo código, mesmas regras; só blocos, sementes e dados alterados)

Replicação em dados não utilizados com **o mesmo instrumento e a mesma implementação**. Não é confirmação por
implementação independente. Blocos `c01`–`c10`, alturas 33.191–54.512, L ≈ 2.190, N_eff 1,98–2,08.

**Resultado dos critérios pré-registrados: C1 replicado em 10/10 blocos; C2 replicado em 10/10 blocos; C3 com
rejeição de GUE finito (CDF, K_c) em 10/10.** Não houve falhas de critério.

| Quantidade (por bloco, mín–máx, salvo indicação) | m4-v1 (10.001–40.000) | m4-v2 (40.001–70.000) |
|---|---|---|
| Detecções (nulo primário) | 33–35 | 32–34 |
| Inconclusivos (total na faixa) | 3 (131 em b03 e b05; 5² em b08) | 2 (131 em c09; 127 em c10) |
| Detecções sem correspondência no catálogo (total) | 0 | 0 |
| p(S) | 1·10⁻⁴ (piso) | 1·10⁻⁴ (piso) |
| Fração do conjunto-escore acima do limiar | 0,042–0,051 | 0,040–0,053 |
| Claramente detectáveis = elegíveis C2 | 16 | 14–16 |
| Recuperação entre claramente detectáveis (mín) | 1,000 | 1,000 |
| Fração C2 com abs(razão−1) ≤ 10⁻⁶ (mín) | 1,000 | 1,000 |
| Máx abs(razão−1) entre elegíveis | 2,6·10⁻⁹ | 1,6·10⁻⁹ |
| Mediana abs(razão−1) entre elegíveis (pior bloco) | 3,9·10⁻¹⁰ | 5,1·10⁻¹⁰ |
| Máx abs(razão−1) nas 47 linhas (fora do critério) | 1,6·10⁻⁶ | 1,8·10⁻⁶ |
| Q (mín); p(Q) Holm | 1,000; 0,010 (piso) | 1,000; 0,010 (piso) |
| Linhas detectadas nos 10 blocos | 33 | 32 |
| Detecções nulo GUE (secundário) | 23–29 | 20–26 |
| BH: detecções; subconjunto de Hann; C1/C2 | 25–28; sim; 10/10 e 10/10 | 25–27; sim; 10/10 e 10/10 |
| Hann × BH, máx Δrazão entre elegíveis | 1,4·10⁻⁷ | 1,5·10⁻⁷ |
| C3 rejeições com Holm: GUE CDF / R₂ / K_c | 10 / 1 / 10 | 10 / **0** / 10 |
| C3 rejeições com Holm: Poisson CDF / R₂ / K_c | 10 / 10 / 10 | 10 / 10 / 10 |
| Var(s) | 0,1582–0,1624 | 0,1599–0,1633 |
| Inclinação de Var(s) com log E (descritiva) | 0,0026 | 0,0044 |
| CUE: RMS da CDF ao limite / à predição corrigida | 0,0078–0,0096 / 0,0060–0,0080 | 0,0074–0,0081 / 0,0049–0,0060 |
| CUE: Var predita (medida) | 0,141–0,148 (0,158–0,162) | 0,149–0,151 (0,160–0,163) |
| CUE: ruído amostral GUE | 0,0029 | 0,0029 |

Mudanças relatadas (descritivas):

- **log 127:** detectada nos 10 blocos de m4-v1. Em m4-v2, detectada em 6, não detectada em 3 (c02, c04, c07) e
  inconclusiva em c10. O z previsto pela amplitude de referência caiu para 3,24–3,41, contra 3,30–3,47 em m4-v1,
  junto ao limiar (limite superior ≈ 3,27–3,30). A detecção acompanha o z previsto: não detectada onde o previsto
  é ≤ 3,26. É uma mudança de detectabilidade prevista pelo instrumento, não evidência de mudança nos coeficientes.
- **5²:** inconclusiva em b08 (m4-v1) e detectada nos 10 blocos de m4-v2. **log 131:** detectada em 2, inconclusiva
  em 2 e não detectada em 6 blocos de m4-v1; em m4-v2, inconclusiva em c09 e não detectada nos demais.
- **Elegibilidade:** a regra, recalculada por bloco, excluiu p = 53 em 8 blocos e p = 47 em 1 (z previsto abaixo de
  1,5 × limite superior). O número de elegíveis caiu de 16 para 14–16 com o aumento da altura.
- **C3/R₂:** a rejeição isolada em b02 (m4-v1) não se repete. Em m4-v2, nenhum bloco é rejeitado; os p Holm vão de
  0,061 a 0,912 antes do ajuste. As rejeições de CDF e K_c persistem.
- **Var(s):** continua abaixo do envelope GUE finito e aumenta lentamente com a altura.
- **CUE:** a distância à predição corrigida diminuiu (0,0049–0,0060), mas continua 1,7–2,1 vezes a escala de ruído.
  A variância predita segue abaixo da medida em 0,010–0,013. O desvio persiste, com magnitude um pouco menor, com
  N_eff ≈ 2, fora do domínio validado. A aproximação não foi ajustada.

**Limites da interpretação.** As conclusões C1 e C2 mostraram estabilidade em duas faixas disjuntas, sob o mesmo
protocolo e o mesmo código. Os p estão nos pisos de resolução. Os blocos não são independentes, e as faixas
diferem em altura. Não houve implementação independente. Não há reconstrução de dinâmica ou de operador, nem achado
classificado como C.

### Auditoria por implementação independente (três blocos já analisados)

Plano e tolerâncias congelados antes da comparação (`independent/PLAN.lock.json`). A comparação não é cega: o autor é o
mesmo e os resultados agregados já eram conhecidos. Detalhes em [AUDITORIA_INDEPENDENTE.md](AUDITORIA_INDEPENDENTE.md).

- **Dentro da tolerância, nos três blocos:**
  - D4, D5 (razões das 47 linhas: Δ ≤ 3,3·10⁻¹¹), D6, D7 (M2: Δ ≤ 7·10⁻¹¹) e D9;
  - todas as verificações estatísticas S1–S13: σ com 1,1–1,2% de diferença mediana; limiares compatíveis; nenhuma
    linha claramente decidida com status diferente; vereditos C1 e C2 iguais; p dos envelopes M2 compatíveis.
- **Fora da tolerância, investigados:**
  - D1: FWHM da referência por `brentq`, erro relativo ≤ 2,5·10⁻¹⁰;
  - D3: consequência do deslocamento de malha. Na mesma malha, ΔF ≤ 5,5·10⁻⁹;
  - D2: condição de malha idêntica; valores dentro da tolerância;
  - D8: interpolação linear de P₁ na análise CUE da referência, erro ≤ 3,9·10⁻⁵ na CDF, efeito ≤ 0,1% nas distâncias.
  Nenhum altera C1–C3.
- **Linhas junto ao limiar:** log 127, log 131, 5², 107–139 e a elegibilidade de p = 53 e p = 47 mudam de status
  entre implementações, dentro da incerteza Monte Carlo. Isso confirma o caráter inconclusivo ou variável já relatado.
- **Não verificado:** implementação por outra pessoa ou linguagem; demais blocos; Blackman–Harris; densidade θ na
  cadeia completa.

## Limitações registradas

- Os 10.000 primeiros zeros já foram consultados por v1, v2, v3 e pela auditoria; os resultados M1–M3 não são
  confirmatórios. As faixas 10.001–40.000 (m4-v1) e 40.001–70.000 (m4-v2) foram analisadas uma única vez cada,
  sob protocolos congelados. 70.001–100.000 continua não processada.
- A replicação m4-v2 usa o mesmo código de m4-v1; um erro de implementação comum às duas não seria detectado por ela.
- Pisos de resolução na faixa nova: p(S) 10⁻⁴; p(Q) e envelopes M2 10⁻³ (Holm 0,01). Rejeições no piso não informam
  a magnitude além dele.
- Linhas perto do limiar são inconclusivas quanto à detecção significativa com B = 999. Mais realizações ou um critério com margem, se
  pré-registrados, reduziriam essa indeterminação.
- A densidade θ só foi comparada no termo suave (diferença ≤ 4·10⁻¹¹), não na cadeia completa. Inversão harmônica
  não executada.
- A comparação M2 com o modelo CUE de dimensão efetiva não foi executada.
- Calibração sintética limitada pela positividade da densidade nos blocos que começam em γ₁: 33 linhas no pilot,
  63 no full.
- Sem Git: os fontes de cada execução são copiados para `results/<run>/code/`, e o m3-v2 para `archive/code_m3-v2/`.
- O pico agregado de memória com 4 processos não é medido.

## Log de atividades e decisões

- **12/09/2026:** Etapa 0 (protocolo v1). Implementação inicial M1–M3 e execuções v1 (depois invalidadas).
- **13/09/2026 — auditoria e revisão:**
  - Quadratura do termo suave com aliasing (picos espúrios a cada ~0,4066). Instrumento substituído por NUFFT
    validada contra soma direta (erro ≤ 7·10⁻¹⁰) e quadratura composta com teste de convergência. O custo por
    realização caiu de ~33 s para ~30 ms.
  - Nos zeros, a escala de ruído interna faz lóbulos laterais parecerem significativos. A escala passou a vir de
    σ_nulo(t) calculado nos controles.
  - GUE denso (raio 1/√2) e tridiagonal (diagonal com variância pela metade) corrigidos. O teste de
    concordância denso × tridiagonal passou a exigir variância 0,16–0,20 e diferença < 0,015. Medido no M1:
    0,1803 × 0,1774, distância sup entre CDFs 0,008.
  - Normalização de R₂ por contagem fixa, média de Montgomery por bin e termo desconectado de Hann corrigidos.
    Algoritmo de pares por offsets vetorizados.
  - Relatórios passaram a conter apenas afirmações derivadas das métricas medidas.
  - Testes: 25 aprovados (invariância por permutação, NUFFT × direta, resposta de Hann, recuperação de amplitude
    e fase por injeção nos níveis, detector, catálogo, matching um a um, ajuste conjunto, controles, R₂ de Poisson
    plano, rampa GUE do K_c).
  - Protocolo m3-v2 congelado após pilot/dev/val, antes de holdout/full.

- **13/09/2026 (tarde) — resposta à auditoria `docs/ANALISE_RESULTADOS.md`:**
  - Confirmadas e corrigidas todas as observações de prioridade 1 e 2 que envolvem código (PROTOCOLO §8.1):
    estatística de decisão assimétrica, reuso de nulos entre limiar e escore, janela e densidade não propagadas,
    blocos M2 fixos, manifestos sobrescrevíveis, fator 2 na validação, teste de envelope não simétrico, relato de
    memória, recuperação do código.
  - Reclassificações de interpretação registradas (§8.5): Guinand–Weil como B, τ = 1 como heurística, Bogomolny
    com CUE, R versus Q para fase.
  - m3-v2 preservado e verificado contra o lock. m3-v3 pré-registrado antes de rodar. Hann congelado após
    pilot/dev/val; BH congelado antes de sua primeira execução.
  - Testes: 35 aprovados, 10 novos. Eles cobrem: pico fora da malha com decisão igual com ou sem refinamento;
    propagação e rejeição de janela/densidade; resposta Blackman–Harris; recuperação por injeção com BH; estimador
    com conjugado exato quando o conjugado vaza; critério estrito da validação; vínculo validação/conjunto; blocos M2
    obrigatórios; calibração do teste simétrico; integração do M3 com conjuntos nulos disjuntos.
  - A contagem do holdout passou de 36 para 35, reproduzindo a auditoria. A análise mostrou que `log 131` também
    fica dentro da incerteza Monte Carlo do limiar.

- **17/09/2026 — Etapa 11 (fontes e matriz):** fontes F1, F2, F3, F4, F6, F11 e J1 lidas com página (F5 e F7 parciais);
  matriz de operadores atualizada com evidências (K2a, K3a, K4, K5a, K5b, K7, K8, K9); 27 entradas sustentam decisão,
  1 pendente (K7 M4). Análises em [ETAPA11_K5B_ANALISE.md](ETAPA11_K5B_ANALISE.md) e
  [ETAPA11_PENDENCIAS_DERIVACAO.md](ETAPA11_PENDENCIAS_DERIVACAO.md). **11.3b encerrada** com itens abertos
  ([ETAPA11_3B_ENCERRAMENTO.md](ETAPA11_3B_ENCERRAMENTO.md)). 11.6: K12 e controle Dirichlet declarados em
  `results/etapa11_6_controles/`.
- **19/09/2026 — texto anterior da linha 11 da tabela (substituído por estar desatualizado; preservado aqui):**
  > | 11 | Fórmulas de traço e classes de operadores | M4 | `em execução` | 14/09/2026 | Plano e matriz **preliminar** revisados em 11.3: [ETAPA11_PLANO.md](ETAPA11_PLANO.md), [ETAPA11_MATRIZ_OPERADORES.md](ETAPA11_MATRIZ_OPERADORES.md), `etapa11_matriz_operadores.csv`, `etapa11_evidencias.csv` | Seis pontos da auditoria e ajustes 11.3b-1 tratados (N1 de K5a/K7/K9 → PC; campos `situacao`/`conferencia`; fontes arquivadas com SHA-256 em `archive/fontes_etapa11/`); códigos não usáveis para seleção/exclusão enquanto houver PC (matriz §0.3, 11.3b); 11.4 concluída como entrega documental preliminar ([ETAPA11_CORRESPONDENCIAS.md](ETAPA11_CORRESPONDENCIAS.md), `etapa11_correspondencias.csv`, 20 relações; ajustes 11.4-1), sem liberar seleção ou congelamento de testes; 11.3b **encerrada em 17/09/2026** com itens abertos registrados ([ETAPA11_3B_ENCERRAMENTO.md](ETAPA11_3B_ENCERRAMENTO.md); estado ao encerrar: [ETAPA11_3B_FORMULA_EXPLICITA.md](ETAPA11_3B_FORMULA_EXPLICITA.md): L-EF1 parcial (termo arquimediano derivado em H2: [ETAPA11_3B_TERMO_ARQUIMEDIANO.md](ETAPA11_3B_TERMO_ARQUIMEDIANO.md); aplicabilidade a 𝒢 depende de F5; classe suficiente 𝒜 em [ETAPA11_3B_ADMISSIBILIDADE.md](ETAPA11_3B_ADMISSIBILIDADE.md) com Z1 derivado em [ETAPA11_3B_Z1_CONTAGEM.md](ETAPA11_3B_Z1_CONTAGEM.md), certificado intervalar com cauda analítica; L-EF1: fechamento documental pendente de F5 e J1; H1 formulada em [ETAPA11_3B_H1_FORMULACAO.md](ETAPA11_3B_H1_FORMULACAO.md) e [ETAPA11_3B_H1_R5_ESTIMADOR.md](ETAPA11_3B_H1_R5_ESTIMADOR.md): S1 quantificado, S3b derivada condicionalmente com taxa O(ε²) e constantes independentes de t e ε, R5 formalizado com S2-ratio (implementado) × S2-complexo (extensão) e cálculo finito B sob declaração prévia em `results/etapa11_r5/`; cruzamento exploratório com C2: contaminação > τ só em linhas não elegíveis; diagnósticos de R5 encerrados; Lema de Cauda Projetada proposto e Q_k(u) derivado ([ETAPA11_3B_H1_CAUDA_PROJETADA.md](ETAPA11_3B_H1_CAUDA_PROJETADA.md): frequências nas bordas A, B; Rota B incondicional insuficiente; cota-alvo uniforme em ε e η formulada; B_main derivada por deslocamento de contorno; representação R-EF-χ fixada, sem truncamento em altura; proposição P-RH: cota uniforme em ε condicional a RH; força avaliada sob declaração (híbrida): com Lema 5′, majorante < 1e-6 em 361/461 pares elegíveis; zeros dominam; passagem ao truncamento abrupto derivada (P-RH-trunc); termo de transição Θ_k(U₂) calculado sob declaração (B): margens todas positivas, orçamento inalterado; para reduzir a majorante, zeros são o gargalo; decomposição da parcela dos zeros: L₂ e janelas adjacentes dominam; Lema 4′ derivado e avaliado sob declaração (híbrido, sob RH): condição suficiente ≤ 1e-6 em 461/461 elegíveis com d₁ = 8; **certificada computacionalmente em (8, 2), condicional a RH, para M^math** (execução 1 inválida por enclausuramento; execução 2 substituída por lacunas de justificativa; execução 3 substituída; execução 4 vigente e congelada, com adendos 1–3, c₁ e c₂ recalculados internamente e testes T1–T9): 461/461 elegíveis, 1.178/1.410 pares; **resíduo contra o catálogo 𝒦 certificado (§II.21, `DECLARACAO_CERT_CONTAMINACAO.md`): |a_k·(F* − M_𝒦)| ≤ 10⁻⁶|c_k| sob RH, para M^math, em 461/461 elegíveis (máx 6,6091·10⁻⁷) e 1.093/1.410 pares, sem corte em U₂; testes T1–T15; termo determinístico ρ_Δ certificado (§II.22, `DECLARACAO_CERT_DENSIDADE.md`): |a_k·(F^rvm − M_𝒦)| ≤ 10⁻⁶|c_k| sob RH, para M^math, em 461/461 elegíveis (máx 6,6213·10⁻⁷) e 1.089/1.410 pares, com a cota de densidade recalculada sob a base atual (dependência herdada eliminada); testes T1–T21; erro das ordenadas ρ_ord certificado (§II.23, `DECLARACAO_CERT_ORDENADAS.md`): |a_k·(F^tab − M_𝒦)| ≤ 10⁻⁶|c_k| sob RH e H-tab (não certificada), para M^math, em 461/461 elegíveis (máx 7,313·10⁻⁷) e 1.024/1.410 pares; testes em duas rodadas (rodada 1 preservada); camada numérica ρ_num (§II.24, `DECLARACAO_CERT_NUMERICO.md`): fidelidade (N) incondicional |r̂_k − X_k/c_k| ≤ 6,3·10⁻¹¹ nos elegíveis e ligação (T) |r̂_k − 1| ≤ 10⁻⁶ sob RH e H-tab em 461/461 elegíveis (1.024/1.410 pares), sem alarmes; C2 inteiro, S1, S3a, S3c e auditoria independente pendentes; protocolo de auditoria em [PROTOCOLO_AUDITORIA_CERTIFICADO.md](PROTOCOLO_AUDITORIA_CERTIFICADO.md)**; auditoria integral independente pendente; Lema C formulado; passagem ao estimador registrado pendente); H1 aberta), L-EF2a/b revisadas em 11.3b-2/3 (completude da tabela B nos 30 blocos, fator 2, restos com prefatores, cota certificada do termo determinístico), L-EF2c aberta; fontes F1–F7 `bloqueado` por acesso de rede ([ETAPA11_PENDENCIAS_FONTES.md](ETAPA11_PENDENCIAS_FONTES.md)), C02 derivada, C11/C19 PC por fontes inacessíveis; checagens em `results/etapa11_3b/`); 11.5–11.6 pendentes; nenhum candidato implementado; `candidates.py` segue como rascunho não avaliado |
- **19/09/2026:** derivação D1 do controle Dirichlet escrita (P1 e P2 conferem, sem adendo). Ponto de retomada em
  [ESTADO_ATUAL.md](ESTADO_ATUAL.md).

### M4 — faixa final m4-v3 (70.001–100.000), primária + reprodução

Detalhes em [RELATORIO_CONSOLIDADO.md](RELATORIO_CONSOLIDADO.md) §5 e §9.

- **Primária:** C1 e C2 replicados em 10/10 blocos, sem detecção sem correspondência no catálogo. C3 rejeita GUE
  finito em CDF e K_c (10/10) e não rejeita R₂ (0/10). Blackman–Harris também replicou 10/10.
- **Reprodução:** determinísticas D1–D9 dentro da tolerância em todos os blocos; vereditos de família idênticos. As
  diferenças de status ocorrem só em linhas não claramente decididas.
- **Regras:** R2 acionada (S4 em d05, d09, d10). A causa é erro de desenho do plano: S4 centrado em α em vez de
  (B+1−u)/(B+1). Ver `results/m4_v3_joint/INVESTIGACAO_R2.md`. R2 permanece registrada; R1, R3 e R4 não foram
  acionadas.
- **Todos os 100.000 zeros foram usados.** Não resta faixa reservada nesta tabela.

## Próximo passo

**Atualizado em 19/09/2026 (detalhes em [ESTADO_ATUAL.md](ESTADO_ATUAL.md) §5–§6):**
- 11.6, controle `ctrl-dirichlet-v1`: declaração e derivação D1 prontas; próximo é o código novo (cálculo dos zeros de
  L(s, χ), verificações V1–V4, caminho novo no instrumento) e testes; depois piloto, cálculo completo e execução.
- 11.5: protocolo dos testes discriminantes (não iniciado).
- Controles dinâmico e aritmético da 11.6: dependem de dados (tabela de níveis do estádio; autovalores de Maass com
  paridade).

Registro anterior (14/09/2026):

1. Etapa 11 (classes de operadores), com fontes primárias.
2. Verificações abertas:
   - implementação por outra pessoa ou linguagem;
   - densidade θ na cadeia completa;
   - inversão harmônica;
   - corrigir S4 numa versão futura do plano: centrar em (B+1−u)/(B+1), incluir a variabilidade do limiar estimado e calibrar a regra conjunta sem pressupor independência entre blocos sem justificativa.
3. Confirmações adicionais exigiriam dados novos (tabelas de maior altura); os 100.000 zeros já foram consumidos.


### 19/09/2026 — caderno de hipóteses e revisão de escopo

- **Estado:** entrega documental `validado`; experimentos propostos `não executado`.
- Criada a pasta [hipoteses](../hipoteses/README.md): balanço do projeto, seis perguntas candidatas, bibliografia parcial, sequência de trabalho e revisão do estudo de poder recebido nesta sessão.
- Prioridades propostas: previsão transferível de erros espectrais (P-R1) e simetrias/filtros aritméticos em Collatz (P-C1, ligado a CL0–CL5). Não há achado novo reivindicado nem protocolo experimental congelado nessa pasta.
- O registro espectral v2 permanece vigente. Registradas ressalvas sobre sinal/ruído versus poder, dependência estatística e o expoente bibliográfico de H-002; nenhum protocolo existente foi alterado.
- Executado: leitura documental, busca web dirigida, aquisição de fontes, conferência de hashes e links locais. Sem novos zeros, simulações ou commits; código científico congelado preservado.
- Próximo: resolver a interpretação do poder antes da produção do estádio, concluir a triagem bibliográfica de P-R1 e preparar CL0. Ver [plano](../hipoteses/PLANO.md).

### 22–25/09/2026 — `ctrl-dirichlet-v1`: zeros calculados, V1/V2 reprovadas, passe de completude D3

- **Estado:** χ₋₄ `validado` depois do passe D3 (falta a V2′); χ₅ `em execução` (passe D3 rodando); o resultado
  original das duas execuções é `inconclusivo` por falha de completude e fica preservado como está.
- **Execuções do script congelado** `dirichlet/dirichlet_zeros.py` (`65056bc2…`), 12.000 zeros por caractere:
  χ₋₄ terminou 22/09 08:41 (142.714 s, 295.458 avaliações, 1 retomada); χ₅ terminou 24/09 13:51 (273.409 s,
  295.351 avaliações, 2 retomadas, sendo uma por reinício da máquina em 22/09 ~21:00).
  Nos dois, **V3 e V4 passaram e V1 e V2 reprovaram**: `all_checks_passed: false` nos dois manifestos.
- **Diagnóstico** (`dirichlet/completude/DIAGNOSTICO_V1V2.md`, `2fdacab5…`): a varredura com passo d̄/8 perde **pares**
  de zeros separados por menos de um passo. Em χ₋₄, sete pares (14 zeros), com separações de 0,0247 a 0,0896 contra
  passo local de 0,0914 a 0,1005; S = N − θ/π mostra platôs planos com degraus de exatamente −2. Descartados salto de
  ramo em θ (Stirling, ≤ 3·10⁻²⁰) e falha de refinamento (`bisection_fallbacks: 0`). Rótulo B.
- **Adendo:** [ADENDO_DIRICHLET_3.md](../results/etapa11_6_controles/ADENDO_DIRICHLET_3.md) (`02340a5c…`), gravado
  antes do código e da execução do passe; fixa Etapas A/B/C, o certificado D3-C1, as re-verificações V1′–V4′, o custo
  e três previsões falsificáveis (§8).
- **Código novo:** `dirichlet/completude/completude_d3.py` e `test_completude_d3.py` (5 testes, 243 s, todos passaram).
  O script congelado é importado, nunca editado.
- **Passe D3 em χ₋₄** (23/09 04:30; 23.096 s; 47.373 avaliações): Etapa A varreu 802 intervalos acima de 1,6 d̄ com
  passo d̄/32 e recuperou **14 zeros**; Etapa C não foi necessária. Certificado D3-C1 fecha (medianas +0,498 → +0,500,
  dispersão 0,04); V1′ com diferenças −0,087, +0,335, +0,067, +0,201 (tolerância 3,0); V3′ e V4′ passaram.
  Dado de trabalho: `zeros_chi_m4_12000_completo.txt` (`81fdfc0a…`), 11.986 zeros originais + 14 recuperados,
  γ_último 9.749,443063 (era 9.758,910852). **Nenhum zero original foi alterado** (previsão §8.2 confirmada);
  previsão §8.3 confirmada.
- **χ₅:** déficit medido pelo certificado na lista original = **6 zeros** (3 pares), dentro da previsão §8.1 (5 a 30).
  Limitação registrada: a regra de localização de degraus do D3-C1 (|m_{j+1} − m_j| ≥ 1,5) só apontou 2 das 3 regiões,
  porque um degrau no meio de uma janela se divide entre duas medianas. Isso **não** produz falso positivo — a
  condição de nível continua reprovando a lista —, mas tornaria a Etapa C incompleta se ela fosse necessária.
- **Desvio operacional registrado:** o §7 do adendo previa interromper χ₅ com SIGTERM antes de a V2 do script congelado
  avançar; não havia ninguém na máquina quando a varredura terminou e a V2 rodou inteira (117.564 s), acusando 3.002
  contra 3.000 no bloco alto. Nada científico muda: a V2′ do §5 é exigida de todo modo.
- **Em execução (25/09 14:45):** passe D3 de χ₅ (790 intervalos) e V2′ de χ₋₄ (varredura com passo d̄/16 no bloco
  9001–12000, mais o passe de completude na lista recomputada).
- **Próximo:** V2′ de χ₅; depois o instrumento do controle nos 8 blocos das listas corrigidas e, só então,
  `preditor_pr1_v2.py` da H-004.

### 25/09/2026 — mudança de direção: custo de CPU passa a exigir previsão; estádio encerrado por prioridade

- **Estado:** regra `validado` (documental); estádio `encerrado por prioridade`; diagnóstico do estádio `em execução`
  com classificação limitada.
- **Regra nova:** [ADENDO_REGISTRO_v2_2.md](../results/registro_hipoteses/ADENDO_REGISTRO_v2_2.md) (`0b505348…`) —
  "nenhuma produção longa sem ganho científico discriminante, viabilidade demonstrada e custo limitado". Longa = acima
  de 4 horas-CPU acumuladas; estudo de viabilidade tem exceção com teto, réplicas e regra de parada declarados; poder
  só decide por intervalo de Wilson, nunca por frequência pontual.
- **Errata 1** (`b56b0470…`): o estudo de poder do estádio em execução estima **marginais**, com G, g01 e g04 gerados
  como espectros independentes, e não estima o critério conjunto; reclassificado como **diagnóstico preliminar**, que
  não autoriza produção. Teto real passou a ser `RLIMIT_CPU` (86.400 s no PID 206589, `NLWP = 1` conferido), porque
  `timeout` mede parede e `nice` não é orçamento. Extensão sequencial de 40 para 60 réplicas **revogada** (não preserva
  cobertura de 95%). Sementes derivadas de `hash((name, cond))` variam entre processos e não são gravadas: a execução
  **não é reproduzível** e carrega essa limitação.
- **Errata 2** (`9deef4f6…`), da segunda revisão do usuário: (i) marginal abaixo do alvo **não** reprova — reprovar
  exige o limite **superior** de Wilson abaixo do alvo, e encerrar por orçamento ou prioridade é outra coisa, que não
  se relata como insuficiência demonstrada; (ii) a cota P(conjunto) ≤ min(marginais) exige marginais do **mesmo**
  experimento, e não foi demonstrado que sub-blocos independentes representem os que seriam extraídos de G, logo o
  diagnóstico não estabelece cota para o desenho conjunto nem para o estádio real; (iii) "amplitude não prevista" ≠
  "amplitude prevista igual a zero" — `ratio_to_theory` e `phase_error_rad` dessas linhas saem como **não aplicável**,
  com motivo, e os brutos e avisos ficam preservados; (iv) descartada a minha proposta de usar marginais ≥ 0,9 para
  rebaixar E-C2bb a descritivo, que seria escolher uma versão mais fácil do controle a partir do diagnóstico.
- **Decisão:** produção do estádio bloqueada e desenho atual **encerrado por prioridade**, não por insuficiência
  demonstrada. Sem desenho conjunto e sem produção reduzida nesta rodada. O diagnóstico termina dentro do teto, é
  relatado com a classificação limitada e tem o custo de CPU medido.
- **Fila:** fechar a V2′ de χ₋₄ → H-004 quando as dependências dela estiverem satisfeitas (declaração §5: verificações
  do controle, instrumento nos 8 blocos, depois o preditor) → P-R1, bibliografia e CL0.
- **CL0 delegado** à outra sessão local (`hipotese-riemann-6c`), por pedido do usuário, com o escopo, as regras de
  rótulo e pré-registro, os limites de arquivo (nada em `src/riemann_spectra`, nada nas pastas com processos rodando) e
  o estado de F-001 a F-003.

### 25/09/2026 — CL0: especificação, protocolo e configuração do laboratório Collatz

- **Estado:** CL0 `validado` como entrega **documental**; CL1 `não executado`; CL2–CL5 `pendente`. Nenhum experimento
  foi executado e nenhuma afirmação de novidade é feita.
- **Entregues** em [results/collatz_cl0](../results/collatz_cl0/README.md), os três congelados com hash:
  `ESPECIFICACAO_CL0_v1.md` (`5556a070…`), `PROTOCOLO_CL0_v1.md` (`29ca9d5b…`) e a configuração
  `collatz_cl1_v1.toml` (`7d00d0ef…`).
- **Especificação:** separa Σ₂, ℤ₂, Q_ímpar, ℤ e ℕ_{>0}, com invariância e medida de cada um; fixa a convenção T-tempo
  (ciclo {1,2} com período 2) e a conversão para C-tempo; dá ficha de \(\mathcal L_g\), \(P\), \(U\) e \(\mathcal L_+\)
  com espaço, medida, norma e domínio antes de qualquer palavra sobre espectro; e lista nove observáveis (O1–O9) com
  mapa, espaço, medida, normalização, significado e rótulo máximo sustentável.
- **Fatos A com página:** conjugação Φ∘S∘Φ⁻¹ = T e vetor de paridades (Bernstein–Lagarias, pp. 1–2); Aut(S) = ℤ/2ℤ com
  V(x) = −1−x (p. 2); Conjectura de Periodicidade e sua equivalência com a autoconjugação (p. 3; Monks–Yazinski,
  Teorema 2.1, p. 3). Registrada a correção do usuário: Ω(3) = −4/9 (Monks–Yazinski, Exemplo 2, p. 3), logo Ω **não**
  leva positivos em negativos embora V leve.
- **Derivações próprias** (Anexo A, elementares e a reverificar como B em CL1/CL4): F_n = 2ⁿ e ζ_T = (1−2z)⁻¹; a
  fórmula exata do ciclo x = b/(2ⁿ−3ᵏ) com conferência das palavras de comprimento 1 e 2; contração de razão
  exatamente 1/2 dos dois ramos inversos em ℤ₂, com P**1** = **1** reverificando a conservação de Haar; e
  \(\|\mathcal L_+\|_{\ell^1}=1\), \(\|\mathcal L_+\|_{\ell^2}=\sqrt2\), \(\|\mathcal L_+\|_{\ell^\infty}=2\).
- **Pré-registro:** oito verificações com **resposta conhecida antes da execução** (F_n, c_n de Lyndon, Möbius nos dois
  sentidos, coeficientes da zeta, soma ponderada (a+b)ⁿ, Fix(T) = {0,−1}, Fix(T²) = {0,−1,1,2}, ciclo positivo {1,2}).
  Reproduzi-las é B e só B. **Divulgado no próprio protocolo:** esses valores foram conferidos por cálculo de rascunho
  no diretório temporário da sessão antes de serem congelados — segundos de CPU, sem artefato em `results/`, sem
  manifesto; isso não é o piloto de CL1.
- **Custo:** aplicado o adendo 2 do registro v2 (`0b505348…`, erratas `b56b0470…` e `9deef4f6…`). CL0 é texto e não é
  produção; CL1 recebe teto de segurança de 0,5 hora-CPU com `OMP_NUM_THREADS=1` e parada por orçamento; CL2 em diante
  é exponencial no período e exige configuração nova, benchmark e, acima de 4 horas-CPU, os quatro requisitos do §3.
- **Desvio registrado:** o plano propunha `src/riemann_spectra/collatz/`; como o código de m3/m4 está congelado e sob
  lock, o pacote novo será `collatz/` na raiz. Nada em `src/riemann_spectra/`, em `configs/*.lock.json` ou nas pastas
  das três execuções em andamento da 11.6 foi tocado.
- **Fonte nova:** o PDF de Bernstein & Lagarias, cujo download falhou em 19/09 (403/429), foi obtido em 25/09 —
  `archive/fontes_etapa11/collatz_cl0_20260925/bernstein_lagarias.pdf` (`476b0149…`, 16 pp., cópia do autor), com
  `aquisicao.json` próprio e linha no `MANIFESTO.csv`. O registro da falha de 19/09 foi preservado. F-003 segue
  `proposta`: a triagem não muda, só o estado da fonte.
- **Executado nesta entrega:** leitura de fontes (pp. 1–3 e 15 de Bernstein–Lagarias; pp. 2–3 de Monks–Yazinski),
  redação, conferência de hashes citados e validação sintática da configuração. Sem commit.
- **Próximo:** CL1 — criar o pacote `collatz/` com testes de invariantes e executar o piloto de períodos 1–12 sob a
  configuração congelada. Não iniciado aqui.

### 25/09/2026 (tarde) — orçamento medido do instrumento e identidade dos dados da H-004

- **Orçamento** (`dirichlet/orcamento/ORCAMENTO_INSTRUMENTO.md`, `2e67b472…`, com
  `ORCAMENTO_INSTRUMENTO_ANEXO1.md`, `54339d77…`): medido **só com níveis sintéticos** (bordas dos blocos por N̄_χ⁻¹
  nos índices, substitutos GUE, nenhum bloco reservado aberto). Custos por bloco de 3.000 zeros: nulo shuffle 341 s
  (e02) a 453 s (f04), nulo GUE 226 s, calibração sintética 58 s, aritmética 67 s (valor conservador), instrumento
  ~1 s. **Oito blocos: 1,55 a 1,8 hora-CPU**, 1,3 a 2,4 h com margem de ±30% — abaixo do limiar de 4 horas-CPU que
  define produção longa. Retomada por bloco, sem checkpoint interno (perda máxima de ~14 min de CPU).
- **Decomposição da aritmética, medida variando uma contagem por vez** (anexo 1): base 4,16 s; controle de fase
  **0,000204 s por realização** (999 realizações = 0,20 s, 0,5% da etapa); precisão **1,948 s por perturbação**
  (20 = 38,96 s); rms 0,069 s. Threads = 1 conferido no processo; CPU por `getrusage` incluindo filhos; razão
  CPU/parede 0,87–0,89 por contenção. Custo do próprio exercício: ≈ 0,18 hora-CPU.
- **Caminho dirigido mais barato descartado:** construção + aritmética nos 6 blocos reservados custaria ≈ 0,15 h-CPU
  contra 1,55–1,8 h do controle completo. A economia não paga adendo, verificação de equivalência e código novo.
  Recomendação registrada: executar o controle como declarado.
- **Identidade dos dados** (`results/registro_hipoteses/H-004/ADENDO_H004_2.md`, `a5d071be…`): conjunto de dados = lista
  corrigida pelo D3 (`zeros_chi_m4_12000_completo.txt`, `81fdfc0a…`; manifesto `851a6c95…`), com o vínculo à execução
  reprovada preservado. **Valores inalterados, contagem igual (12.000), indexação mudou a partir do índice 4223**:
  bordas 6.000, 9.000 e 12.000 correspondem aos índices originais 5.996, 8.990 e 11.986; e01 é idêntico; e02 ganha 4
  recuperados, e03 ganha 6, e04 ganha 4 e o topo recua para 9.749,443063. Reserva **não** reduzida. Registrado o acesso
  já ocorrido aos blocos reservados pelo passe D3 (larguras, θ e certificado; nenhuma observável do instrumento).
- **Carregador:** `preditor_pr1_v2.py` preservado; `preditor_pr1_v3.py` difere só na pré-condição e nos caminhos, exige
  as cinco verificações do manifesto D3 e o SHA-256 do arquivo analisado, e só roda depois de um teste de equivalência
  que mostre `blocks` idêntico ao de v2 nas entradas em que v2 roda. χ₅ entra por complemento hasheado.
- **CL0** encerrada como entrega documental (outra sessão), com a divulgação do rascunho preservada; **CL1 não
  executada** nesta rodada.
- **Sequência acordada:** orçamento fechado → validação dos dados corrigidos (V2′ em curso; passe de χ₅ em curso) →
  complemento de identidade de χ₅ → controle completo nos 8 blocos → H-004, sem ajuste entre as duas análises.

### 25/09/2026 — pesquisa bibliográfica e perguntas além da calibração

- Entrega documental em `hipoteses/RODADA_BIBLIOGRAFICA_20260925.md` e `PERGUNTAS_20260925.md`: quatro fontes primárias obtidas e parcialmente lidas, com hashes e proveniência. Propostas P-R5/P-R6/P-C2a **pendentes**, sem alegação de novidade.
- `results/collatz_cl0/ERRATA_CL0_1.md` separa Q_odd como pontos eventualmente periódicos do shift da inclusão Φ(Q_odd)⊆Q_odd para Collatz; a igualdade não é assumida. Textos congelados preservados.
- Verificações desta entrega: hashes dos PDFs, manifesto e congelamento CL0; links locais dos documentos novos. Sem simulação, CL1, leitura de dados reservados ou interferência nas validações. H-004 mantém a sequência autorizada. Sem commit.
- Próximo trabalho documental: especificar P-R5, aprofundar antecedentes e formular limites de identificabilidade; Collatz requer confronto com literatura de operadores antes de promover proposta a teste.

### 25/09/2026 — plano complementar de dependências e transientes de Collatz

- Criado `hipoteses/PLANO_COLLATZ_DEPENDENCIAS_TRANSIENTES.md`, a pedido do usuário: alvo principal sobre variância normalizada das árvores inversas e dependências entre palavras; alvo secundário sobre sobrevivência finita antes de chegada/saída. São formulações propostas, não teoremas demonstrados nem lacunas estabelecidas.
- C-D0 **validado** como entrega documental; C-D1–C-D3 **pendentes**; C-D4–C-D5 **não executados**. A leitura de fontes próximas deve anteceder qualquer piloto. Atualizados os vínculos no plano Collatz e no índice de hipóteses.
- Nenhuma enumeração, experimento, acesso a dados reservados ou mudança na CL0 congelada. Próximo: revisão dos momentos/dependências nas fontes primárias e do estado posterior em Wirsching/citações. H-004 e as validações mantêm a sequência própria. Sem commit.

### 25/09/2026 — ampliação para investigar ponte direta Collatz–Riemann

- A pedido do usuário, criado `hipoteses/PLANO_PONTE_DIRETA_COLLATZ_RIEMANN.md`. Prioridade: conferir Meinardus (2001), cujo resumo institucional relaciona Collatz a um núcleo de séries de Dirichlet gerado por ζ. Fonte completa **não conferida**: acesso ao PDF bloqueado por 403/antibot; falha arquivada. Isso não é evidência sobre zeros ou RH.
- Separados os alvos de relação funcional, relação com zeros e consequência para localização. Rotas alternativas: séries de órbitas e operador/traço/determinante; todas **pendentes** de derivação. Documentos de planejamento anteriores vinculados ao novo escopo.
- Nenhum cálculo científico, enumeração, acesso reservado ou alteração de protocolo congelado. Próximo: obtenção/leitura do antecedente e ficha de um primeiro passo não tautológico. Sem commit.

### 25/09/2026 — P1 da ponte direta: leitura de Meinardus (2001)

- PDF obtido pelo usuário via Tor (pasta de downloads do Tor Browser), copiado somente-leitura para `archive/fontes_etapa11/ponte_collatz_20260925/meinardus_2001_mannheim261.pdf` (SHA-256 `08ebcc73…`, 15 pp.). Proveniência em `aquisicao_tor_usuario.json` (a falha 403 anterior foi preservada); linha nova no `MANIFESTO.csv`; B18 em `hipoteses/BIBLIOGRAFIA.md`.
- Nota `hipoteses/leituras/B18_MEINARDUS_2001.md`: texto inteiro lido; Teors. 1–5 conferidos nas imagens. **P1 (Meinardus): validado.** Resultado negativo para o nível 2: ζ é o gerador trivial (a sequência constante é invariante sob qualquer τ, e Tζ = (1−2^{−s})ζ é identidade). Os zeros de ζ não codificam Collatz nessa construção (A). A obstrução multiplicativa (τ não respeita o produto de Euler) fica como heurística (D).
- Pontos de atenção registrados: índice n=1 em (8) é erro tipográfico por n=0; a troca soma–integral de Perron não foi auditada.
- Citações posteriores: busca breve com três candidatas **não lidas**; pendente. Sem cálculo, enumeração ou alteração de protocolo congelado. Sem commit.
- Próximo: ficha P2, com uma propriedade que mude ao trocar τ e interaja com a estrutura multiplicativa; primeira pergunta concreta: a limitação de D ↦ D_τ no H² de séries de Dirichlet.
- Varredura bibliográfica Collatz–Riemann registrada em B18 §5: **nenhuma ligação com ζ ou com seus zeros além do gerador trivial**. As bibliografias anotadas de Lagarias não mencionam zeta; a série de Siegel usa Perron sem ζ; Bell–Lagarias (2015) mostram fronteiras naturais, o que restringe a rota 2. Siegel I.5 e Bell–Lagarias ficam **pendentes** de leitura integral.

### 26/09/2026 — leitura de Bell–Lagarias (2015) e Siegel (Parte I.5)

- PDFs do arXiv arquivados somente leitura em `archive/fontes_etapa11/ponte_collatz_20260925/`, com duas linhas novas no `MANIFESTO.csv`. Notas `hipoteses/leituras/B19_BELL_LAGARIAS_2015.md` e `B20_SIEGEL_2021_PARTE_I5.md`; entradas B19/B20 na bibliografia.
- **Retificação de B18 §5:** a fronteira natural de Bell–Lagarias **não** obstrui a rota 2 em séries de Dirichlet. Contraexemplo (A): m ≡ 0 (mod 3). A continuação depende da distribuição de O⁻(m), via Mellin em t → 0⁺.
- **Siegel:** ζ entra como série da constante x; seus zeros não têm papel. Erro encontrado: (2.25), (2.26) e os resíduos do Cor. 2 estão errados como impressos. Derivei formas corrigidas e as conferi numericamente: impressas falham; corrigidas batem a ≤1e-12 em q=3,5,7. A confirmação independente vem da Prop. 1 do autor (polo duplo em s=1 independente de x). Comandos: `python3 hipoteses/leituras/verificacoes/siegel_2111_07883_original.py` (31 s) e `…_corrigida.py` (112 s); log ao lado. O Teor. 3 não é afetado.
- Conclusão: nenhuma das três fontes com série de Dirichlet de Collatz (Meinardus, Siegel e a leitura de Mellin de Bell–Lagarias) liga Collatz aos zeros de ζ. Em todas, ζ aparece como série da constante. Candidata a P2 (D): densidade e termo de erro de O⁻(5)/O⁻(16), ainda sem mecanismo para os zeros. Sem commit.

### 26/09/2026 08:00 — situação das execuções (consulta do usuário)

- **V2′ de χ₋₄** (PID 201421, `completude_d3.py --carater chi_m4 --v2`): `em execução` há 17 h 12 min (16 h 51 min de CPU, sem `RLIMIT_CPU`). A varredura com passo d̄/16 está em t ≈ 9.524 do bloco alto [≈7.561, ≈9.749], com 2.688 zeros recomputados, 86.436 avaliações e 0 re-varreduras de lacuna, ou seja, ≈ 90% do bloco. Estimativa de término: ~2 h. O log de stdout está vazio; o progresso sai só pelo checkpoint `progresso_d3_v2_chi_m4.json`. Autorizada pela fila de 25/09, depois da regra de custo (acima de 4 h-CPU, portanto execução longa).
- **Passe D3 de χ₅:** **terminou 26/09 04:42** (Etapa A: 790 intervalos, 50.018 s; 6 zeros recuperados em 3 intervalos; Etapa C: 0; lista corrigida com 12.006 zeros; certificado B `passed=True`, medianas +0,492 → +0,495). χ₅ passa a `validado` após D3, e falta a V2′. Registro anterior "χ₅ em execução" desatualizado.
- **Diagnóstico de poder do estádio:** **terminou com erro** em 25/09 22:01, depois de 24.069 s. Completou G (com e sem sinal) e g01/com_sinal (40/40 réplicas); abortou em g04 com `ValueError: FWHM 0.3381 grande demais para a calibração sintética` (`instrumento_estadio.py:419`). JSON parcial preservado em `estadio/estudo_poder_estadio.json`. Estado: `inconclusivo` (execução parcial). O estádio já estava encerrado por prioridade; não se propõe nova execução.

### 26/09/2026 — recebimento do PDF de Meinardus

- Localizado `261_2001.pdf` no download interno do Tor do usuário e copiado ao acervo como `ponte_collatz_20260925/meinardus_2001.pdf`. Original preservado; nenhuma permissão alterada. PDF de 15 páginas, não criptografado; capa confere título, autor e Nr.261/2001. SHA-256 de origem e cópia coincidem (`08ebcc736ad2…`). Recebimento e manifesto registrados; tentativas anteriores preservadas.
- Obtenção concluída; leitura matemática **pendente**. Nenhum processo científico ou dado reservado consultado nesta entrega.

### 26/09/2026 — propostas baseadas no acervo e nos resultados disponíveis

- Criado `hipoteses/DIRECAO_EXPERIMENTAL_20260926.md`: EXP26-1 (inversão do vazamento), EXP26-2 (assinaturas de perda seletiva), EXP26-3 (identificação aritmética), EXP26-4 (contagem dos ramos de Collatz) e EXP26-5 (condições para um teste direto com zeros). Todos **pendentes**, sem piloto ou novidade estabelecida. Não substituem H-004.
- Consultados o estado, a declaração H-004 e as notas B14/B18–B20 de outras sessões; não realizada nova auditoria integral dessas leituras. A indicação anterior de leitura de Meinardus pendente referia-se à entrega local de recebimento, não invalida a leitura já registrada pela outra sessão.
- Nenhum dado reservado aberto, cálculo científico executado ou processo alterado. Próxima entrega proposta: identificabilidade e ficha prévia para EXP26-1, com controle de complexidade e orçamento antes de simulação. Sem commit.

### 26/09/2026 — prioridade revista e ficha prévia EXP26-2

- Incorporadas as ressalvas do usuário: H-004 inalterada; EXP26-2 principal; EXP26-1 condicionada a estudo de condicionamento e referência de ajuste conjunto direto; EXP26-4 com bibliografia/modelos/benchmark antes de execução; EXP26-3 posterior.
- Criada `hipoteses/FICHA_EXP26_2_PREVIA.md`: retirada aleatória, pares próximos, pares adjacentes aleatórios e lacuna contígua; referências simples e com informação espectral; dados T0 divididos por espectro pai; decisão e itens necessários ao congelamento. É ficha de desenvolvimento, não pré-registro completo.
- Incorporada identidade A₅(x)+A₁₆(x)=⌊x⌋−4 no mapa acelerado, para 8≤x na faixa em que a convergência de todos os iniciais é estabelecida. Barina consultado em fonte primária; convergência externa não dá automaticamente a classificação local dos ramos nem seu custo.
- Nenhuma simulação/enumeração, acesso a resultados reservados ou intervenção nos processos. Estado dos testes: **não executado**. Sem commit.

### 26/09/2026 — correções da conta de viabilidade de EXP26-2

- Criada `hipoteses/EXP26_2_REVISAO_VIABILIDADE.md`: ΔK_c inclui interferência; experimento bayesiano de uma lacuna não é teto do B0 completo; MA=MJ em k=2 sob igual seleção; M0 mede falso diagnóstico seletivo. V1 conferida no código: contagem suave com tolerância 3 e S não estimado, não Turing certificado.
- Ficha atualizada para conta sintética prévia, teto proposto 600 s-CPU, com regra de decisão ainda a declarar. Nenhum cálculo iniciado. GUE e K_c não encerram automaticamente hipóteses sobre resíduos aritméticos complexos. Ranking de intervalos por recuperação/custo registrado como possível objetivo, sem alegação de otimalidade.
- Apenas leitura de código-fonte e revisão documental; nenhum processo ativo ou dado reservado acessado. Sem commit.
- **Atualização 26/09 10:40 — V2′ de χ₋₄:** a varredura com passo d̄/16 terminou às 10:14 com **3.000 zeros** no bloco alto, a mesma contagem da lista corrigida pelo D3. O processo segue no passe de completude sobre a lista recomputada (Etapa A: 210 intervalos acima de 1,6 d̄, passo d̄/32). Pelo ritmo do D3 de χ₋₄ na mesma faixa (~36 s/intervalo), a estimativa é de ~2 h, com término por volta de 12:30 e cerca de 21,5 h-CPU no total. Esse passe **não grava checkpoint** (`v2_prime` chama `stage_a` sem `state`): se for interrompido, a varredura é preservada, mas a Etapa A recomeça. A comparação V2 (contagem e posições) só sai no fim.

### 26/09/2026 12:32 — V2′ de χ₋₄ concluída: χ₋₄ `validado`

- `completude_d3.py --carater chi_m4 --v2` (PID 201421) terminou 26/09 12:32:06 (início 25/09 14:45). Parede ≈ 21 h 47 min; CPU ≈ 21,3 h; a varredura V2′ sozinha levou 70.146 s e 96.469 avaliações.
- **Resultado V2′ (bloco 9001–12000):** recomputação com passo d̄/16 → 3.000 zeros; lista corrigida → 3.000; **mesma contagem**, diferença máxima de posição **5,8·10⁻¹⁰**. O passe de completude na lista recomputada (210 intervalos, passo d̄/32) recuperou **0** zeros. O certificado ficou nivelado (15 janelas, spread 0,040, sem degraus nem janelas fora do nível).
- **Manifesto** `manifesto_d3_chi_m4.json` (SHA-256 `edef331b…`): V1, V2, V3, V4 e certificado final `passed=True`; `passou=True`. Lista de trabalho `zeros_chi_m4_12000_completo.txt` (`81fdfc0a…`) inalterada desde 23/09.
- **Estado:** χ₋₄ passa a `validado` (D3 + V2′). χ₅: `validado` após D3, com a V2′ pendente.
- **Próximo na fila** (confirmado em 26/09 pelo código congelado, ver entrada seguinte): V2′ de χ₅. Pelo custo desta execução, deve ficar acima de 20 h-CPU, possivelmente o dobro, já que o passe D3 de χ₅ foi ~2,2× mais lento que o de χ₋₄. Pela regra de 25/09, deve ter teto (`RLIMIT_CPU`) declarado antes de iniciar. Sugestão: gravar checkpoint também na Etapa A da V2′, que hoje não grava.

### 26/09/2026 — complemento de identidade de χ₅ (ADENDO_H004_2 §6)

- Gravado `results/registro_hipoteses/H-004/ADENDO_H004_2_COMPLEMENTO.md` (SHA-256 `f61ecb49…`, em `.sha256`); o adendo 2 foi reconferido intacto (`a5d071be…`). **§6 satisfeito.**
- Identidade de χ₅ conferida elemento a elemento: 11.994 originais + 6 recuperados (três pares próximos), diferença ≤ 4,5·10⁻¹⁰. Indexação muda a partir de 6.336. f02 fica idêntico; f03 recebe 2 recuperados; f04 recebe 4, e o topo recua de 9.510,050 para 9.506,172. O acesso para identidade foi declarado.
- **Correção de rumo:** na resposta ao usuário desta manhã afirmei que a V2′ de χ₅ não era pré-condição da H-004. **Estava errado.** `preditor_pr1_v3.py` exige V1–V4 no manifesto D3 dos **dois** caracteres (`CHECKS_REQUIRED`), e o de χ₅ não tem V2. Sem a V2′ de χ₅, a H-004 fica não executada por bloqueio. Nada foi relaxado.
- **Caminho da H-004:** declaração de custo com teto para a V2′ de χ₅ (≈ 40–50 h-CPU estimadas; sugestão: checkpoint também na Etapa A da V2′, verificado por teste antes) → V2′ de χ₅ → controle nos 8 blocos (1,55–1,8 h-CPU) → preditor v3.

### 26/09/2026 — mudança de norte: H-004 adiada; VN-1 (variância numérica e órbitas curtas) executada

- **H-004 adiada por prioridade** (decisão do usuário): `results/registro_hipoteses/H-004/ADENDO_H004_3.md` (`85e5ebee…`). O ganho esperado é baixo (projeção linear de um teorema; desenvolvimento com 0,99998) diante de 40–50 h-CPU para a V2′ de χ₅. A reserva e02–e04/f02–f04 fica mantida. **V2′ de χ₅ não será executada** por ora.
- **Novo norte:** voltar à pergunta original de espectroscopia inversa. Onde os dados se afastam do GUE, verificar se as órbitas periódicas curtas (primos) explicam o desvio.
- **VN-1:** ficha `hipoteses/FICHA_VARIANCIA_NUMERICA.md` (`bbbcb7b9…`) congelada às 13:38:51, com previsões calculadas só com primos (`previsao.json`, 242 s CPU) e o script de medição congelado antes de rodar. Código novo: `src/riemann_spectra/number_variance.py`, 8 testes passando. Fonte: Lugar–Milinovich–Quesada-Herrera, arXiv:2211.14918 (transcrição da eq. 19 de Berry 1988; original IOP não obtido).
- **Resultado** (`results/variancia_numerica_20260926/RESULTADO.md`; medição em 3,5 s):
  - Q1 (ζ): **sucesso** em 9/9 blocos. Σ² fica muito abaixo do GUE e segue Berry a ~0,001–0,005, inclusive nas ressurgências previstas (b05, L = 20: 0,458 previsto, 0,457 medido).
  - Q3 (χ₋₄, sem órbita log 2): **conjunto correto preferido**, Δχ² = 164.
  - χ₅: inconclusivo (Δχ² = 6,9 < 9), na direção prevista.
  - Rótulos B. Q3 depende de uma extensão a χ não conferida em fonte; novidade não estabelecida.
- **Próximo:** conferir a extensão a L(s, χ) na literatura (Bogomolny–Keating; famílias de L); ficha da estimativa inversa, isto é, recuperar os períodos das órbitas curtas a partir de Σ²(L) sem catálogo; gráficos pendentes.

### 26/09/2026 — conta sintética EXP26-2 concluída

- Execução técnica `validado`; avanço ao piloto `inconclusivo` em k=2/12. Resultado negativo registrado em k=6/30: pela regra declarada, parar esta versão de B1 no ensemble examinado. Nenhum caso autorizou avançar.
- 120 espectros pais GUE de 3.000 níveis; 40/40/40 desenvolvimento/calibração/avaliação; máscaras agrupadas por pai na incerteza. Custo da execução concluída 113,25 s-CPU. Primeira tentativa falhou por importação ausente antes de gerar espectros, preservada; correção técnica declarada e reserva de 10 s dentro do teto original 600 s.
- Código novo loss_viability.py; declaração, lock e artefatos em results/exp26_2_viabilidade_20260926/. Oito ajustes convergentes; atualização linear conferida contra recomputação, erro máximo 5,11e-15; hashes conferidos.
- Relatório RELATORIO.md: ganhos não são comparações a FPR efetiva idêntica; nenhum teto bayesiano estimado. Ranking por custo segue proposta, sem piloto nem economia demonstrada. Nenhum dado real/reservado lido ou processo externo alterado; sem commit. Preservadas decisões mais recentes sobre H-004 e VN-1.
- **26/09 (tarde), sequência da VN-1:**
  - **Extensão a χ conferida em fonte:** Bogomolny–Keating 2013 (B22), eqs. (26), (30)–(33), (55). Adendo `results/variancia_numerica_20260926/RESULTADO_ADENDO_1.md`. Q3 segue **B**; **novidade excluída**, porque o efeito dos primos que dividem q já está no artigo. B21/B22 na bibliografia; PDF de BK arquivado (`bed4651d…`).
  - **Estimativa inversa por Σ²: não executada, por redundância verificada.** Σ²(L) é uma integral do fator de forma K(τ), que o projeto já mede (`form_factor.py`, K_c no C3), e os períodos log p já foram recuperados sem catálogo (C1). Inverter Σ² seria um caminho mais ruidoso até o mesmo resultado.
  - **Candidata para o próximo passo:** o pico de K_c em τ = 1 (C3), hoje com explicação apenas heurística (D) e com crítica registrada em `docs/ANALISE_RESULTADOS.md`. A altura do pico depende da distribuição de x_n − (n − ½), ou seja, de S nos zeros, cuja variância de longo alcance é justamente o que a VN-1 validou (saturação de Σ²). Falta derivação e ficha própria.

### 27/09/2026 — PT-1: pico de K_c em τ = 1

- Ficha `hipoteses/FICHA_PICO_TAU1.md` (`3e2b44e6…`) congelada antes da medição. Módulo `src/riemann_spectra/bragg_peak.py` com 4 testes; previsões só com primos (132 s). Controle GUE: valida a parte incoerente (viés de ~7%), mas não a correção de 1/6. Adendo técnico 1: correção de serialização JSON antes de ver qualquer valor.
- **Resultado** (`results/pico_tau1_20260926/RESULTADO.md`): primário **inconclusivo** (25/30 na faixa B, com 27 exigidos; 28/30 acima das alternativas GUE e uniforme); agregado **incompatível** (média medida 3,01 contra 6,94 prevista). O pico é real e não é GUE, mas o modelo superestima sua altura por um fator de ~2,3. Valores idênticos aos armazenados do C3.
- **Diagnóstico exploratório:** a variância dos k-desvios bate com Σ²_Berry − 1/6 a ~0,005, confirmando a correção de amostragem nos zeros. A coerência de fase medida é 0,39 da gaussiana (0,0126 ± 0,0005 contra 0,033). **A falha está na gaussianidade**, não na estrutura de segunda ordem.
- Pergunta aberta (D): a função característica de D_k em 2π. Novidade da identidade de 1/12 aplicada ao pico não pesquisada. Sem commit.

### 27/09/2026 — busca de um norte na literatura: momentos negativos discretos

- A pedido do usuário (foco em ciência), foram triadas candidatas na literatura: momentos negativos de ζ′/L′ nos zeros, lei de Gram e correções de tamanho finito. Escolhida como norte proposto: **Conjectura 7 de Pearce-Crump (arXiv:2606.25094, jun/2026)**, Σ 1/|L′(ρ,χ)|² ∼ (A_q/2π)T. Nota `hipoteses/leituras/B23_PEARCE_CRUMP_2026.md`; B23/B24 na bibliografia; PDFs arquivados.
- A conjectura vem de heurística; o artigo não traz teste numérico. Inclinações previstas: ζ 3/π³; χ₋₄ 2/π³; χ₅ 5/(2π³).
- **Custo medido:** |Z′(γ)| para ζ via mpmath: média de 288 ms/zero (mediana 120, máximo 876), ou ~8 h-CPU para 100 mil zeros. L(s,χ) nos zeros 1–3.000: 0,08–0,6 s/zero (χ₋₄) e 0,16–1,1 s/zero (χ₅), ~1 h-CPU no total.
- Nenhuma ficha congelada; nenhum cálculo de L′ feito além do benchmark. Próximo: ficha com previsão, alternativas e análise de ruído (cauda pesada).

### 27/09/2026 — MN-1: teste numérico da Conjectura 7 de Pearce-Crump

- Ficha `hipoteses/FICHA_MOMENTOS_NEGATIVOS.md` (`d31515d1…`) e código de análise congelados antes de qualquer derivada. Uma correção na regra de fragilidade foi feita antes de rodar e registrada na ficha. Módulo `src/riemann_spectra/discrete_moments.py`, 4 testes.
- Derivadas |L′(ρ)| em ζ (zeros 1–20.000) e em χ₋₄ e χ₅ (zeros 1–3.000, fora da reserva da H-004): 2,5 h-CPU, dentro dos tetos.
- **Resultado** (`results/momentos_negativos_20260927/RESULTADO.md`):
  - χ₋₄: R = 0,655 [0,592; 0,715], previsto 2/3 → **Conjectura 7 favorecida**;
  - χ₅: R = 0,827 [0,753; 0,901], previsto 5/6 → **favorecida**;
  - as alternativas sem fator e com só os fatores de Euler ficam excluídas; decisões não frágeis;
  - ζ converge para a constante de Gonek (0,912 → 0,963 → 0,992 da constante, com a altura).
- **Rótulo C** (novidade a investigar): nenhum teste numérico anterior foi achado numa busca breve. Próximos passos: busca bibliográfica adequada; extensão a mais caracteres e à Conjectura 8.

### 27/09/2026 — MN-2 (Conjectura 8) e busca ampliada

- Busca ampliada: Hiary–Odlyzko 2011 (B25) já confirmaram a conjectura de Gonek para ζ (a calibração da MN-1 é B). A tese do autor (B26) e o artigo não calculam L′(ρ,χ): o teste para χ continua C.
- **MN-2:** ficha `hipoteses/FICHA_MOMENTOS_NEGATIVOS_C8.md` (`d96f1f0d…`) congelada antes do cálculo.
  - χ₋₄: R₈ = 0,490 [0,430; 0,549], previsto 1/2 → **favorecida**, excluindo H0 (1) e o fator da Conj. 7 (2/3);
  - χ₅: 0,753 [0,673; 0,835], previsto 4/5 → **favorecida**, sem separação de 5/6, como previsto na ficha;
  - resultado em `results/momentos_negativos_20260927/RESULTADO_C8.md`.
- Em χ₋₄, cada momento exige o seu fator aritmético (2/3 e 1/2).
- Próximo: consulta bibliográfica formal e ao autor; mais caracteres (condutor composto, complexos), o que exige calcular zeros novos com declaração de custo.

### 27/09/2026 — busca formal de novidade (MN-1/MN-2)

- `results/momentos_negativos_20260927/BUSCA_NOVIDADE.md`: zbMATH Open (3 consultas), arXiv (2), citações do artigo (0 indexadas) e de Gonek 1989 (78, OpenAlex). **Nenhum teste numérico anterior** das Conjecturas 7 e 8; o único trabalho numérico, Hiary–Odlyzko 2011, trata só de ζ. MathSciNet inacessível (assinatura); Semantic Scholar limitado por taxa.
- Rótulo C mantido, agora com busca documentada. Próximo: consulta ao autor (decisão do usuário).

### 27–28/09/2026 — MN-3 (χ₈, χ₁₂): interrompida nos tetos de CPU

- Ficha `hipoteses/FICHA_MOMENTOS_NEGATIVOS_MN3.md` (`57720029…`) congelada às 23:07; pipeline das 23:08 às 07:16.
- **As três frentes pararam no teto declarado (RLIMIT_CPU), sem extensão automática:**
  - zeros de χ₈ e χ₁₂: varredura de 2.000 zeros concluída e **V1 aprovada**; parou na **V2** (reexame com passo pela metade) em 1.689/2.000 (χ₈) e 1.760/2.000 (χ₁₂), com ~8 h-CPU cada;
  - extensão de ζ: 23.200/27.000 derivadas (teto de 1 h).
- Nenhuma derivada de χ₈/χ₁₂ foi calculada; nenhum resultado do teste existe.
- **Erro de estimativa:** previsto ~12 h-CPU, gasto ~17 h até aqui. A V2 sobre toda a faixa custa quase tanto quanto a varredura, o que não pesei direito. Falta estimada para concluir como declarado: ~4 h-CPU (V2 restante, V3, V4, derivadas, ζ). Tudo retomável pelos checkpoints.
- Aguarda decisão do usuário.

### 28/09/2026 — MN-3: retomada (ADENDO_MN3_1) concluída às 10:06

- **χ₁₂:** V1–V4 **aprovadas**; derivadas e L(2ρ) calculadas (`derivadas_chi_12_2000.txt`, `L2rho_chi_12_2000.txt`).
- **χ₈:** **V2 reprovada.** O reexame com passo pela metade achou 2.002 zeros contra 2.000 da lista principal (`manifest_chi_8_2000.json`, `ed68096d…`). V1, V3 e V4 aprovadas; a V1 passou com diferença −1,76, dentro da tolerância de 3, compatível com um par perdido. **Derivadas não calculadas**, como declarado na ficha §2. É a mesma falha de pares próximos de χ₋₄/χ₅. A correção pelo passe D3 exige decisão nova.
- **ζ:** parou de novo no teto, em 26.300/27.000 derivadas; L(2ρ) de ζ não rodou.
- Nenhuma análise executada; nenhum resultado do teste visto. Aguarda decisão do usuário.

### 28/09/2026 — MN-3: adendo 2 e desligamento abrupto da máquina

- Usuário autorizou o `ADENDO_MN3_2` (correção de χ₈ pelo passe D3; conclusão de ζ). Hashes registrados.
- Derivadas de ζ 1–27.000 **concluídas** (571 s na sessão).
- **Desligamento abrupto às 10:39:** o journal termina sem mensagem de shutdown. A causa não pôde ser confirmada (falta de energia ou proteção térmica). A máquina tem 2 núcleos físicos e rodou 3 processos pesados em paralelo por mais de 12 h.
  - Perdido: o cálculo de L(2ρ) de ζ, que não tem checkpoint e será refeito.
  - Preservado: o checkpoint da correção de χ₈ (88/133 intervalos da Etapa A, 0 zeros recuperados até ali; JSON íntegro).
- Retomada às 10:44 **em série** (χ₈ D3 → derivadas de χ₈ → L(2ρ) de ζ), com um processo por vez para reduzir a carga térmica. Tetos do adendo 2 mantidos por sessão.
- **12:23 — série concluída.** Correção de χ₈: 2 zeros recuperados (par 1.470,227/1.470,279), lista com 2.002 = contagem da V2, verificações aprovadas. L(2ρ) de ζ refeito.

### 28/09/2026 — MN-3: resultado

- `analise_mn3.py` rodou com todos os hashes conferidos. **χ₁₂:** Conj. 7 R = 0,501 [0,445; 0,555] (previsto 1/2); Conj. 8 R = 0,340 [0,301; 0,381] (previsto 1/3), com H7 excluída. **χ₈:** Conj. 7 0,687 [0,605; 0,784] (2/3); Conj. 8 0,558 [0,450; 0,684] (1/2). **Todas favorecidas.**
- Somando MN-1 a MN-3: 4 caracteres, 8 testes, 8 favoráveis. Resultado em `results/momentos_negativos_20260927/RESULTADO_MN3.md`.

### 28/09/2026 — nota enviada ao autor

- Rascunho v0 da nota (`nota_momentos_negativos/nota.pdf`, 4 pp., commit `7793f74`) enviado pelo usuário por e-mail a A. Pearce-Crump (andrew.pearce-crump@bristol.ac.uk). Pedidos: saber de outro trabalho numérico e de problemas no método. Uso de IA declarado. Sem pedido de endosso nem de colaboração.
- Enquanto se aguarda a resposta: não publicar o preprint; preparar o depósito no Zenodo (dados, código, fichas); ler Conrey–Snaith 2007 para avaliar a derivação pela conjectura das razões.

### 28/09/2026 — avaliação da derivação pela conjectura das razões

- Lido Conrey–Snaith 2007 (B27), §7: momentos discretos positivos de ζ′(ρ) com todos os termos de ordem inferior via razões; não trata momentos negativos. Bui–Gonek–Milinovich 2015 recuperam HKO (inclusive k = −1) pelo produto híbrido.
- Conta heurística (D): na receita CFKRS, os fatores ζ-like em p | q permanecem, e isso dá exatamente A_q = (6/π²)∏ p/(p+1). HE corresponde a um tratamento incorreto, o que explica sua exclusão pelos dados. Registrada a correção de uma afirmação anterior minha ao usuário.
- Avaliação em `hipoteses/AVALIACAO_DERIVACAO_RAZOES.md`:
  - etapa A (termo principal para χ): viável;
  - etapa B (termos de ordem inferior, q = 1): difícil, com polos extras no contorno do momento negativo, mas testável nos 27.000 zeros de ζ;
  - etapa C (χ): depois da B.

### 28/09/2026 — Etapa A: fatores aritméticos pelo modelo HKO

- `hipoteses/DERIVACAO_ETAPA_A.md` (D, heurístico). O modelo de Hughes–Keating–O'Connell estendido a L(s,χ), mantendo (1 − 1/p)^{k²} em todos os primos e com média local 1 em p | q, reproduz **exatamente** A_q (Conj. 7) e φ(q)/q (Conj. 8). Conferido numericamente para q = 1, 4, 5, 8, 12 (`results/derivacao_etapa_a_20260928/verifica_fatores_locais.py`).
- Âncora k = 1 (média quadrática: fator φ(q)/q), verificada numericamente de forma exploratória (`ancora_k1.py`, 474 s CPU). Inclinações de 0,447 [0,142; 0,746] (χ₋₄, previsto 0,5) e 0,243 [0,014; 0,467] (χ₁₂, previsto 1/3); a alternativa 1 fica excluída.
- As alternativas excluídas pelos dados (HE, fator trocado) ganham interpretação no modelo. Sem reivindicação de novidade.
- Nota v1: nova §5 com a verificação heurística; PDF com 5 pp. A v0 enviada ao autor fica preservada em `7793f74`.

### 28/09/2026 — pacote do depósito Zenodo (não publicado)

- `deposito_zenodo_mn/` (montagem, README em inglês, `.zenodo.json`, licença MIT para código e CC BY 4.0 para dados) gera `dist/mn_negative_moments_v1/` (54 arquivos, `SHA256SUMS`) e o `.zip` (1,05 MB, `6ac89c00…`). `dist/` fica fora do git.
- **Reprodução conferida:** `reproduce_table.py`, rodando do pacote com a `zeros1` de Odlyzko (não redistribuída; hash conferido), reproduz **exatamente** os 16 números da Tabela 1.
- Só os zeros usados na nota (os blocos reservados da H-004 ficam de fora). Nenhum caminho pessoal nos arquivos.
- **Publicação: decisão e ação do usuário.** Nada foi enviado.
- **DOI reservado pelo usuário: 10.5281/zenodo.23020957.** Inserido na nota ("Data and code"), no README e no `.zenodo.json`; nota recompilada; pacote remontado (`.zip` `c853ed96…`, 1,06 MB). Depósito ainda **não publicado**.
- **Zenodo (28/09):** arquivo enviado pelo usuário conferido: MD5 `38f56e7b…`, idêntico ao pacote final (`.zip` SHA-256 `bd85056d…`). Situação de publicação não confirmada: API do Zenodo bloqueou o acesso (403) e o DOI ainda não resolve (404). ORCID do usuário (0009-0009-8217-1623, dígito verificador conferido) acrescentado à nota, ao README e ao `.zenodo.json` do repositório; o `.zip` enviado **não** foi alterado.

### 28/09/2026 — Etapa B: derivação pela conjectura das razões

- Busca: nenhum trabalho encontrado com termos de ordem inferior (Durkan–Hughes–Pearce-Crump 2026, Pearce-Crump sobre Ng 2026 e Bui–Gonek–Milinovich 2015 tratam de outras coisas ou só do termo principal).
- `hipoteses/DERIVACAO_ETAPA_B_RAZOES.md` (D). O contorno de Conrey–Snaith com peso ζ′/ζ falha: os resíduos extras cancelam os resíduos em ρ. O contorno com o resíduo de 1/ζ(s) e um único deslocamento funciona. A receita dá:
  - Σ 1/|ζ′(ρ)|² = (3/π³)T + O(T^{1/2+ε});
  - Σ 1/|L′(ρ,χ)|² = (A_q/2π)T + O(T^{1/2+ε});
  - Σ |L(2ρ,χ²)/L′(ρ,χ)|² = (φ(q)/q)T/2π + O(T^{1/2+ε}).
  **Sem termos de ordem T/log T.** Conferido na fonte o passo central: CS (2.10), com o numerador levado a 1.
- **Correção de interpretação:** os desvios de altura finita não seriam termos de ordem inferior, mas flutuação de soma de cauda pesada (variância infinita). Conferência exploratória em ζ 1–27.000: janelas de 3.000 com razão entre 0,907 e 1,088, sem tendência; (J − CT)/√T estável.
- Pendente: revisar a nota (§2.2, §6, nova seção); teste em zeros novos com referência CUE (proposta).

### 28/09/2026 — nota v2

- `nota_momentos_negativos/nota.tex` v2 (6 pp.): nova §6, "The ratios conjecture and the error term" (a derivação da Etapa B); §2.2 reescrita (os desvios são flutuação de cauda pesada, com janelas de 3.000 zeros de ζ entre 0,907 e 1,088; a justificativa antiga de "correções de altura finita comuns" foi retirada); razões absolutas descritivas nos resultados (χ: 0,937/0,937/0,970/0,966 e 0,921/0,871/1,023/0,949; ζ com o mesmo número de zeros: 0,920/0,932 e 0,949/0,959); resumo, introdução e discussão atualizados.
- Corrigido antes de compilar: a frase "as alternativas dariam razões absolutas de 1,2 a 3" valia só para a alternativa sem fator (H7 dá 1,04 em χ₅).
- O Zenodo tem a v1. A v2 exige nova versão do depósito (ação do usuário).

### 08/10/2026 — revisão dirigida de openai/math, família 003

- Commit fixado `adc7f1241b42e322a6451854ab7e4b4c146bf78a`; 1.953 arquivos (1.930 módulos OAI), 23,15 MB, hashes reconferidos. Coleta parcial no teto declarado de 2.000 módulos; 89 imports OAI ainda ausentes após deduplicação.
- Conferência local `validado`: identidade polinomial (20.9) por frações exatas e argumento de positividade do Lema 20.2. Isso não verifica as estimativas analíticas da prova global.
- Verificação Lean `bloqueado` na pré-verificação (ferramentas ausentes, fontes parciais); kernel/Comparator não executados. Alvo Endpoint preparado; orçamento não ampliado. Auditoria global `inconclusivo`.
- Revisão em `results/auditoria_openai_math_20261007/REVISAO_20261008.md`; relatório anterior e seu hash preservados, com erros documentados de contagem, páginas e alcance. Manifesto e B28–B30 corrigidos.
- Consequência derivada sob hipótese 7/8: a escala da majorante absoluta gaussiana muda de exp(1/(8ε²)) para exp(9/(128ε²)), ainda sem uniformidade em ε→0. Não substitui RH/H-tab no certificado nem melhora Z1/MN automaticamente. Nenhum zero consultado, simulação nova, publicação ou commit.

### 11/10/2026 — QRH: auditoria da aplicação da densidade de zeros

- Aplicação à equação (16): `validado` no escopo documental/analítico, aceitando o Lema 3.3 de Khale et al., arXiv:2008.09677v3, p. 18. Fonte obtida e arquivada com hash; conferida visualmente.
- Conferidos: tipo angular zero, grau 2, condutor O(U), multiplicidade de no máximo 12 linhas físicas, formação dos rótulos, piso 0,51, limite a=1, fatores deletados e absorção uniforme dos logaritmos. Derivada a cota U^{min(1,5(1-a))+δ}(3+T)^{2+δ}. Não foi encontrada incompatibilidade nessa aplicação.
- Não reconstruída a prova do lema externo, que remete a adaptações de trabalhos anteriores. Auditoria global do QRH continua `inconclusivo`; nenhuma conclusão sobre RH. Próximo ponto: Lema 3/Apêndice B.
- Nota: `hipoteses/leituras/QRH_AUDITORIA_DENSIDADE_20261011.md`; fontes: `results/auditoria_qrh_densidade_20261011/fontes.json`. Sem dados de zeros, simulações, mudanças em protocolos, publicação ou commit.

### 12/10/2026 — Collatz: fechamento dos filtros sob ramos inversos

- Primeiro alvo matemático `validado` por derivação elementar: cada palavra inversa produz uma congruência ou um filtro vazio; módulo comum divisor de 2^{max(v2(q)-m,0)}·3^m·q_odd. A contagem completa não podada L+^m 1 tem período mínimo exatamente 3^m: nenhum módulo fixo representa toda a família exatamente.
- Para R=L+/2 (distinto do operador Haar), norma de Fourier absolutamente somável ≤1; norma sup ≤(3/4)^{floor(m/2)}. Essa normalização não resolve a heterogeneidade na escala natural (4/3)^m. Filtros de módulo ímpar não constante não se estendem continuamente a Z2.
- Cada filtro admite decomposição finita em séries de Dirichlet L no semiplano Re s>1; isso não identifica zeros nem constitui ligação estabelecida Collatz–RH. Antecedente do crescimento 3-ádico: Applegate–Lagarias 1995, p. 195, com árvore podada distinta da contagem desta entrega. Sem reivindicação de novidade.
- Declaração anterior à implementação (11/10): `results/collatz_filtros_20261011/DECLARACAO.md`, f6311b85…. Código novo isolado `collatz/congruence_filters.py`; 7 testes passaram. Piloto exato: 235.872 comparações por palavra, 26.208 por iteração direta, 7 períodos/médias e 1.344 controles diádicos. CPU 5,52 s; parede 5,73 s; teto RLIMIT_CPU=60 s.
- Nota: `hipoteses/COLLATZ_FILTROS_FECHAMENTO_20261012.md`; comandos/resultados/manifesto em `results/collatz_filtros_20261011/`. CL1 não executada, nenhuma enumeração extensa ou dados de zeros. Próximo alvo possível: controle uniforme das escalas intermediárias de Fourier, com normalização declarada e comparação bibliográfica antes de campanha.

### 12/10/2026 — Collatz: memória finita de médias versus densidades

- A=(3/4)L+ preserva a integral em Haar de Z3; F_m=A^m1 tem média 1. Derivado o dual Qf=(3/4)f(x/2)+(1/4)f((3x+1)/2), sem hipótese de paridades aleatórias de órbitas positivas.
- Projeções de μ_m=F_mμ módulo 3^K fecham exatamente em 3^K estados. Contração Hölder de fator 3/4+3^{−α}/4; convergência de massas em variação total majorada pela cauda Pr[Binomial(m,1/4)<K]. Erro de descartar detalhes finos em médias Hölder ≤3^{−αK}[f]_α, uniforme em m. Essas derivações ficam `validado`.
- Controle forte sup_m||F_m−E_KF_m||∞→0 continua `inconclusivo`: foi demonstrada sua equivalência à convergência uniforme de F_m a uma densidade contínua. A cauda em norma de Fourier não foi resolvida pelo controle fraco.
- Relidos Applegate–Lagarias §6, pp. 204–208; a relação das normalizações recupera os valores conhecidos 6/7 e 8/7 da árvore podada. A conjectura de continuidade está formulada em 1995; estado posterior não estabelecido aqui. Sem reivindicação de novidade.
- Obstáculo à ponte direta: n^{−s}, Re s>0, não admite extensão contínua a Z3, portanto a cota fraca não controla diretamente as séries de Dirichlet. Falta também estimar a altura real.
- Declaração anterior: 58f14674…. 6 testes rápidos passaram; piloto exato validou 280 componentes versus expansão de filtros, 4 estacionárias, 52 cotas de variação total e 42 contrações. CPU 0,297 s; parede 0,298 s; teto RLIMIT_CPU=60 s. Sem expansão de níveis.
- Nota: `hipoteses/COLLATZ_MEMORIA_FINITA_20261012.md`; código novo `collatz/coarse_memory.py`; resultados em `results/collatz_memoria_20261012/`. Todos os hashes da entrega anterior reconferidos, sem alteração. CL1, dados de zeros e campanhas extensas não executados. Próximo trabalho: revisão posterior de regularidade 3-ádica antes de escolher o alvo forte ou uma estimativa conjunta de resíduos e altura.

### 12/10/2026 — leituras de Wirsching e dois PDFs fornecidos

- Dois arquivos fornecidos movidos para `archive/fontes_etapa11/collatz_regularidade_20261012/` após conferência de SHA-256, sem alteração. Wirsching preliminar (18 pp.) obtido em Bielefeld; editorial retornou vazio/404 e não foi obtido. Cinco fontes adicionadas ao manifesto (3 PDFs e 2 HTMLs DLMF), preservando bytes anteriores.
- B31: lidas as sete seções de Wirsching preliminar. A densidade real φ e o operador W3 são distintos de nossa ν e Q. A Conjectura 2 exige informação por resíduo na resolução crescente que a estabilidade de médias não fornece.
- B32: leitura dirigida de Tavares v1 (36 pp.), que afirma resolver Conjecturas 1 e 3, preservando (⋆3). As provas globais e certificados não foram auditados integralmente. Derivada localmente a identidade K*(z)=(3/2)^z Γ(z)ζ(1+z)/(3^z−1), −1<Re z<0; os zeros coincidem com os de ζ deslocados. Controle analítico por bases a>1 mostra que o fator ζ é genérico da soma de escalas uniformes, sem prova de RH ou identificação específica com Collatz.
- B33: leitura dirigida de Hateley v1 (73 pp. com capa). Contraexemplo exato ao Lema 4 (δ2 perde metade da massa); perfil c/n incompatível com o operador ponderado 1/m e com o polo de sua série em s=1. Essas conclusões da v1 não são premissas disponíveis. Versões posteriores não auditadas.
- Notas B31–B33 e síntese `hipoteses/COLLATZ_REVISAO_REGULARIDADE_20261012.md`. Fonte real, fonte 3-ádica e custo/resíduos explicitamente separados. Próximo alvo sugerido: cota relativa de geradores g_ℓ(k,a) em janela central e resolução crescente, após definir quantificadores e confrontar provas/dependências.
- Nenhum experimento, script externo, zeros, dados reservados, publicação ou commit. Hashes completos das entregas anteriores de filtros e memória finita reconferidos e intactos.

### 12/10/2026 — Collatz: custo condicionado e resolução residual

- Recorrência conjunta g_ℓ(k,a), lei condicionada w_{ℓ,k} e composição afim: `validado` por derivação. Para ℓ≥16 e 0≤k≤2ℓ, cauda j≥J ≤min(1,5(4/5)^J), sem RH/Collatz.
- Controle absoluto de um passo não dá controle relativo por resíduo: aparece C_ℓ=2·3^{ℓ−1}. Controle relativo crescente e Conjectura 2 seguem `inconclusivo`; não foi propagado erro de truncamento entre todos os passos.
- Declaração ed3b3e30… anterior à implementação; 48 identidades, 181 projeções e 60 cotas exatas passaram. 18 testes rápidos passaram na .venv; Python do sistema sem pytest. CPU 0,156 s, parede 0,156 s, ru_maxrss reportado 261.412 KiB; RLIMIT_CPU=60 s. Sem dados de zeros, CL1, campanhas ou commit.
- Nota: `hipoteses/COLLATZ_CUSTO_RESIDUOS_20261012.md`; código independente `collatz/cost_residues.py`; artefatos `results/collatz_custo_residuos_20261012/`. Próximo alvo: recorrência dos caracteres residuais condicionados ao custo, antes de ampliar resolução.

### 12/10/2026 — Collatz: caracteres condicionados ao custo

- Recorrência exata de caracteres: cada levantamento reduz o condutor em um fator 3, multiplica a frequência por 2^{−j−1} e introduz fase; conserva estados de custo k−j. Identidade `validado`; estimativa de cancelamento `inconclusivo`.
- Referência Haar nas unidades: coeficiente −1/2 nas duas frequências não triviais de condutor 3, zero nas primitivas de condutor maior. Derivada condição suficiente D_ℓ<3/2 para minorante relativa positiva; não demonstrada na janela central. Custos zero dão contraexemplo a contração estrita irrestrita.
- Declaração f05dd9b4…; 1.422 identidades ciclotômicas e 120 de Haar passaram exatamente; 21 testes rápidos passaram. CPU 0,095 s, parede 0,096 s, RSS 17.032 KiB; teto 60 s. Sem dados de zeros, enumeração extensa, CL1 ou commit.
- Nota `hipoteses/COLLATZ_CARACTERES_CONDICIONADOS_20261012.md`; código `collatz/residue_characters.py`; artefatos `results/collatz_caracteres_20261012/`. Próximo alvo: estimativas por condutor na janela central e conferência da referência adequada, antes de ampliar cálculos.

### 12/10/2026 — Collatz: limite central não uniforme

- Para C e K fixos, na janela |k−ℓ|≤C√ℓ, derivada convergência TV dos primeiros K custos para geométricas independentes Pr(J=j)=2^{−j−1}; resíduos convergem a π_K não uniforme. Prova por inclusão-exclusão, majorante somável e razão de coeficientes. Resultado `validado` no escopo da derivação; revisão independente não feita.
- π_1=(0,1/3,2/3); π_2 nas unidades (1,2,4,5,7,8)=(8,16,11,4,2,22)/63. π é estacionária da mistura 1/2,1/2 dos mapas x/2 e (3x+1)/2, distinta do kernel anterior 3/4,1/4. Não há prova de regularidade ou minorante uniforme da densidade em resolução crescente.
- Declaração 74f781b3…; verificação geométrica versus sistema estacionário e projeção passaram; 24 testes passaram. Diagnóstico exato de 24 pares, CPU 0,044 s, parede 0,045 s, RSS 16.684 KiB, teto 60 s. Sem dados de zeros, CL1 ou commit.
- Nota `hipoteses/COLLATZ_LIMITE_CENTRAL_20261012.md`; código `collatz/central_residues.py`; resultados `results/collatz_centro_20261012/`. Próximo alvo: regularidade/minorante de π e comparação bibliográfica, sem inferir K=ℓ do limite com K fixo.

### 12/10/2026 — Collatz: antecedente Tao e regularidade de π

- π identificada exatamente com Syrac de Tao, arXiv:1909.03562v5, Lema 1.12/Remark 1.13. Massas em módulos 3 e 9 já impressas na fonte: reprodução, sem novidade. PDF arquivado com hash, pp.10–11 conferidas visualmente; prova profunda não refeita.
- Aceitando Proposição 1.14, derivada densidade L1 com aproximação L1 superpolinomial. Derivados positividade quase em toda parte nas unidades e obstáculo à limitação: π(−1+3^KZ3)≥2^{−K}; densidade não limitada e não Lp para p≥log3/log(3/2). Não refuta minorante positiva.
- Minorante uniforme e passagem à resolução K=ℓ seguem `inconclusivo`. Identidade exata dos geradores como lei Syrac condicionada ao custo total e aos limites individuais; não é consequência automática dos coeficientes não condicionados de Tao. Próximo trabalho: revisão dirigida de estimativas conjuntas/condicionadas antes de nova grade.
- Declaração a03d082e…; 39 identidades da recorrência da fonte e 52 do ramo fixo passaram; CPU 0,0047 s, parede 0,0052 s, RSS reportado 228.304 KiB, teto 60 s. Sem mínimos experimentais, dados de zeros, CL1 ou commit.
- Nota `hipoteses/COLLATZ_REGULARIDADE_PI_20261012.md`, B34, artefatos `results/collatz_regularidade_pi_20261012/`.

### 12/10/2026 — Collatz: custo conjunto e dois alcances analíticos

- Fórmula conjunta custo/caractere e extração por coeficiente derivadas. Refinamento uniforme q/B=A(θ)+O(1/ℓ) permite TV(p^K,π_K)→0 para K=o(√ℓ), na janela |k−ℓ|≤C√ℓ. Erro relativo aditivo tende a zero para K≤(1/2−ε)log_3ℓ; em k=ℓ exatamente, K≤(1−ε)log_3ℓ. Constantes não avaliadas e revisão independente não feita.
- Aceitando Tao Prop.7.3, derivado decaimento superpolinomial dos caracteres primitivos na resolução K=ℓ, com custo e limites individuais impostos. Prova controla numerador com indicador via majorante positiva; pares (1,2)/(2,1) preservados porque c_i≥2. Não é divisão de coeficiente complexo não condicionado.
- Nem caracteres individuais nem alcance logarítmico dão a minorante por resíduo em K=ℓ: controle agregado segue `inconclusivo`. Estimativa profunda de renovação de Tao não foi refeita. Nenhuma conclusão de RH/Collatz ou novidade.
- Revisão B35/B36: Tao já formula menor massa de Syracuse; Si trata custo condicionado sem nossos limites e não foi usado como premissa. Fontes arquivadas com hash/commit; manifesto anterior preservado.
- Declaração de6b8e1a… e adendo anterior aos pares: 28 majorantes de coeficientes, 39 identidades ciclotômicas e 351 conferências de orientações passaram; 36 diagnósticos parciais não são TV completa. CPU 0,0445 s e 0,0066 s; teto60 s/processo. Sem dados de zeros, CL1, produção extensa ou commit.
- Nota `hipoteses/COLLATZ_CUSTO_CONJUNTO_20261012.md`; artefatos `results/collatz_custo_conjunto_20261012/`. Próximo alvo: estimativa agregada por escala sob condicionamento, com norma e conclusão escolhidas antes de novo cálculo.

### 13/10/2026 — Collatz: mistura L1 condicionada em escalas finais

- Derivado, aceitando Tao Prop.7.3: oscilação O_{m,n}(k)≪_{A,C,ρ}n^{−A}, para |k−n|≤C√n e m≥ρn, log3/(2log2)<ρ<1. Alvo m=ceil(0,9n) fechado como derivação dependente; constantes não avaliadas e revisão independente não feita.
- Separação por corte R e soma t explicita custo restante, limites do sufixo e medida não normalizada. Injetividade do prefixo e controle de colisões permitem Plancherel sem perda exponencial. A cota profunda do sufixo controla numerador com indicador, evitando segunda divisão por probabilidade.
- Minorante por resíduo e escalas sublineares permanecem `inconclusivo`; L1 permite classes excepcionais e não resolve RH/Collatz. Próximo passo: auditar os três pontos críticos da derivação, antes de novos alvos ou CPU.
- Declaração e15f44f4…; 150 decomposições, 714 offsets racionais e 712 offsets modulares passaram. Dois offsets fora do intervalo modular declarado não são falhas. CPU 0,2231 s; parede 0,2439 s; RSS reportado265.244 KiB, teto60 s. Nenhuma oscilação numérica, dados de zeros, CL1 ou commit.
- Nota `hipoteses/COLLATZ_MISTURA_CONDICIONADA_20261013.md`; artefatos `results/collatz_mistura_condicionada_20261013/`.

### 13/10/2026 — auditoria interna da mistura condicionada

- Conferidos preservação dos pares, corte/injetividade, medidas não normalizadas, filtro de frequências e normalização final. Nenhuma falha estrutural encontrada neste escopo; mesma sessão/autoria, NÃO revisão independente ou prova formal. Dependência de Tao Prop.7.3 mantida.
- Correção local: para limiar real b≥0, cauda geométrica é 2^{−floor b}≤2^{1−b}. Fator2 não muda taxa; versão anterior preservada com hash. Convenção de logaritmos explicitada. Scripts e declarações anteriores intactos.
- 126 produtos de Fourier, 28 identidades de Parseval/projeção, 6 massas e 33 cotas de cauda passaram exatamente. CPU0,924 s, parede0,928 s, RSS244.616 KiB reportado, teto60 s.
- Derivado controle do peso de exceções sob p e sua média q. Contraexemplo geral mostra L1 exponencialmente pequeno com classes de massa zero: não é contraexemplo aos geradores, mas bloqueia inferência de minorante sem estrutura adicional.
- Nota `hipoteses/COLLATZ_AUDITORIA_MISTURA_20261013.md`; artefatos `results/collatz_auditoria_mistura_20261013/`. Piores classes e minorante seguem `inconclusivo`; próximo alvo é mecanismo de preenchimento por resíduo e custo, antes de enumerar mínimos. Sem zeros, CL1, produção extensa ou commit.

### 13/10/2026 — prioridade: razões e momentos negativos

- Estado `em execução`. Revisão da antiga Etapa B retirou as conclusões de erro O(T^{1/2+ε}) e ausência de termos inferiores: faltava uniformidade no limite dos deslocamentos. Original preservado em results/razoes_momentos_negativos_20261013/antes/. Resultados numéricos anteriores não foram recalculados nem alterados.
- Derivadas identidades locais de regularização com hipóteses explícitas, resíduos e partes finitas das diagonais, e a contribuição auxiliar de borda quando χ² é principal e L(1/2,χ) não é zero. Partes finitas não são automaticamente termos inferiores discretos.
- Verificações B: 9 testes passaram (5 novos e 4 existentes); experimento controlado com constantes e modelo sintético de dois zeros, cerca de 4,05 s de CPU. Nenhum zero real, dado reservado ou H-004 foi acessado.
- Fontes primárias CFZ e Bui–Gonek–Milinovich arquivadas com hashes; leitura dirigida. Rascunho interno v3 revisado; nenhuma publicação, mensagem externa ou commit.
- Próximo alvo: coeficiente singular do resto da fórmula de razões, termos duais e regime conjunto altura/deslocamento; no momento ponderado, tratar explicitamente a altura 2t do numerador. Só depois derivar termos inferiores e congelar comparação com dados. Não há fórmula completa nem afirmação de novidade.
- Notas: hipoteses/RAZOES_REGULARIZACAO_20261013.md, hipoteses/PLANO_RAZOES_MOMENTOS_NEGATIVOS.md e hipoteses/ERRATA_ETAPA_B_20261013.md.

### 13/10/2026 — R3: polos deslocados e controle CUE exato

- Estado `em execução` para a previsão de L. Derivação local A separa os polosρ eρ+δ: resíduos escalados tendem aos pesos do momento e seus negativos. Contorno fixo englobando ambos não recupera a soma positiva.
- CFZ Teorema4.1, pp.8–9, relido e p.9 conferida visualmente. Média CUE exata para todo N≥1 recupera momento discreto1; cálculo independente por densidade de Vandermonde confirma a esperança sem pressupor troca de limites. Série emε é viés de regularização, não expansão emN nem previsão inferior deL.
- Declaração ae022f47… antes da implementação. Primeira execução1 falha/13 passaram: requisito adicional de monotonicidade estrita falhou no modelo linear exato por arredondamento; adendo prévio à correção, arquivos originais preservados. Execução2:14 testes passaram, CPU4,258s, parede4,677s, teto60s. Controles B, sem certificação intervalar.
- Nota hipoteses/RAZOES_CONTORNOS_CUE_20261013.md; resultados/manifesto em results/razoes_contornos_cue_20261013/. Nenhum zero real, tabela MN ou dado reservado; sem Monte Carlo, publicação ou commit.
- Próximo alvo: coeficiente singular da média de L e separação correta dos polos/termos de borda em regime uniforme. Termos inferiores e confronto com dados continuam pendentes.

### 13/10/2026 — R3: primeira parte finita local

- Estado global `em execução`. Derivada expansão de regularização em janela fixa: S+ε[FP/π±2ΣRe(a conj b)]+O(ε²). FP definida por exclusões simétricas; a,b são coeficientes de Laurent deH/F. Constantes não uniformes em separações, altura ou condutor.
- Resultado negativo local: simetrização remove apenas o termo de assimetria local, não o viés da parte finita. Duas escalas cancelam o termo linear quando presente; o modelo de pares próximos conserva erro relativo da ordem(ε/d)² e pode ultrapassar o alvo. Nenhuma extrapolação foi aplicada aos zeros reais.
- A parte constante do resto I−(B−A)D foi explicitada em termos deFP e coeficientes locais. É condição de consistência, não uma previsão deS ou termo inferior emT.
- Declaração9187366b… anterior; 18 testes passaram (4 novos+14 anteriores), CPU7,769s, parede7,568s, teto60s. Controles B, não certificação intervalar. Nenhum zero real, tabelaMN ou dado reservado; sem commit/publicação.
- Nota hipoteses/RAZOES_PARTE_FINITA_LOCAL_20261013.md; artefatos results/razoes_parte_finita_20261013/. Previsão uniforme por razões e inferiores permanecem pendentes.

### 13/10/2026 — R3: razões discretas e duas constantes principais

- Estado `em execução`. Fontes2025B39/B40 arquivadas comhash, leitura dirigida. Complexos não identificados com absolutos inversos; método de produtos restrito a inteiros não negativos.
- Identidade local A conta zeros por derivada logarítmica com peso inverso deslocado. A diagonal formal DjPj (D quanto à substituição de médias) recuperaκ7/2π eκ8/2π, sem enviar numeradores ao infinito e preservando a correlação de altura2t deC8 via Liouville. Resto uniforme não controlado; a hipótese necessária foi explicitada, sem apresentada como prova.
- ControleCUE A: razão discreta normalizada1+(N−1)tanh(ε/2), derivada deCFZ/Vandermonde. Emε=c/N, limite1+c/2. Primeiro coeficiente por matriz fixa tem esperançaN−1; coeficiente da média é(N−1)/2. Falta de uniformidade em pares próximos impede troca da expansão com a média. Consequência de fórmulas conhecidas, sem afirmação de novidade.
- Declaração prévia;22 testes passaram (4 novos+18 anteriores), CPU11.712s, parede11.322s, teto60s. P7 com cauda analítica de primos, mas aritmética não certificada. Sem zeros reais, dadosMN/H-004, Monte Carlo, publicação ou commit.
- Nota hipoteses/RAZOES_DISCRETAS_MOMENTOS_NEGATIVOS_20261013.md; artefatos results/razoes_discretas_20261013/. Próximo alvo: média completa do gerador e termos duais/bordas; inferiores continuam pendentes.

### 13/10/2026 — R3: geradores diagonais e condição de transferência

- Estado `em execução`. Álgebra A dos geradores completos da diagonal: G7=Y7A7, G8=D8(a+b)D7(v+b)/D7(u+b). Esta segunda forma mantém a correlação deL(2s) viaLiouville. Média completa deL, termos duais e bordas não foram estimados.
- Proposição condicional: seε sup|Rj|≤M(T) emcírculos complexos|u−ν|=ηε, a fórmula deCauchy e a contagem ponderada dão erro de momento≤M(T)/(πη). Estimativa hipóteseD, não demonstrada; M(T) não fixada nem ajustada aos dados. M(T)=o(T) seria suficiente para o termo principal, mas não foi estabelecida. Não se presume potência deT ou ausência de inferiores.
- Declarado por que a relaxação da fonte para shifts pareados não fornece a cota fora do ponto pareado. Sem troca silenciosa de domínio ou derivação de erro√T.
- Declaração prévia;26 testes passaram (4 novos+22 anteriores), CPU35.637s, parede38.881s, teto60s. Controles B por fases locais e integral deCauchy, sem dados de zeros ou médias deL. Sem commit/publicação.
- Nota hipoteses/RAZOES_GERADORES_UNIFORMIDADE_20261013.md; artefatos results/razoes_geradores_20261013/. Próximo alvo: resto da família de médias real, primeiroC7/qfixo. R4/R5 pendentes; não aumentar controles algébricos já aprovados sem necessidade nova.

### 14/10/2026 — R3: perfil polar do erro e soma fora da diagonal

- Estado `em execução`. Derivação local A: εRj→Δj[1+z/(1+λ)] comΔj=πSj−κj(T−A)/2, λ fixo. Uniforme emz no disco indicado, sem uniformidade declarada emλ↓0, altura ou separações. A hipóteseU(M), se válida para todosν, impõeM(T)≥(1+η)|Δj|; a estimativa contém a dificuldade do momento. Não é equivalência integral nem prova das conjecturas.
- Derivada representação exata deRj fora da diagonal na região absolutamente convergente: coeficientes convolvidos deMöbius/Liouville e núcleo oscilatórioK_A,T(log(n/m)). Derivada pareada envolve n≈dh. Continuação/truncamento à região crítica ainda não justificada; nenhuma cota M(T)=o(T) obtida.
- Declaração anterior;8 testes passaram (3 novos+5 pertinentes anteriores), CPU10.099s, parede10.240s, teto60s. ControlesB de um/dois polos artificiais e gerador aritmético8; sem zeros reais ou dadosMN/H-004. Não foi repetida a cadeia anterior de26 testes.
- Nota hipoteses/RAZOES_ERRO_PERFIL_POLAR_20261014.md; artefatos results/razoes_perfil_polar_20261014/. Próximo alvo: representação truncada com erro controlado, preservando o cancelamento fora da diagonal. Sem publicação, mensagem externa, commit ou push desta entrega.

### 14/10/2026 — espaço de teorias e interconexões

- Criada a pasta `teorias/`: README, mapa, modelo de ficha, registroCSV e sete propostasD. Exploração `em execução`; primeiros alvos matemáticos `pendente`. Nenhuma conexão classificada como novidade estabelecida.
- Prioridades: T001 pares raros/correções e T002 correlações fora da diagonal. T003/T004 aproximam filtros, caracteres e condicionamento deCollatz; T005 simetrias funcionais; T006 resolventes/transientes; T007 subtração de singularidades sem circularidade.
- Primeira seleção baseada no acervo e nas notas existentes, sem nova busca bibliográfica externa. Cada ficha distingue base disponível, hipótese, primeiro alvo e forma de fracasso. Protocolos e prioridades da frenteR3 preservados.
- Checagem documental: seteIDs únicos, arquivos correspondentes presentes e32links locais válidos. Sem experimento, enumeração, zeros reais, dados reservados, commit ou push. Entrada: `teorias/README.md`.


### 15/10/2026 — teorias: cinco apostas e filtros matemáticos

- Exploração `em execução`; alvos principais novos `pendente`. Documento `teorias/DIRECOES_20261015.md`; T008 concentração/colisões, T009 Hilbert/memória/primeira passagem, T010 comparação com Gauss–Selberg. T001/T002 seguem prioridades ligadas aos momentos. Nenhuma ligação direta Collatz–Riemann ou novidade estabelecida.
- Derivações elementares A no escopo declarado, sem revisão independente: para o operador amortecido de T009, determinante depende de ciclos e pode perder divergências/transientes; isometria conserva paridade. T010: ramos afins têm ponto fixo projetivo comum, obstruindo conjugação única com todos os ramos de Gauss. T001: controle CUE(2) tem média finita, variância infinita e cauda x^(-3/2); não é inferência para os blocos reais.
- Quatro PDFs primários obtidos, hashes conferidos e anexados ao manifesto sem alterar linhas anteriores. Leitura dirigida em `hipoteses/leituras/TEORIAS_FONTES_20261015.md`; p.9 de Mayer conferida visualmente. Não foi auditada a prova integral dos artigos nem declarada lacuna bibliográfica.
- Trabalho documental/analítico, sem experimento, nova enumeração, dados de zeros ou reservados. Próximos alvos: camada de pares raros no controle; recorrência com correlações cruzadas para Syracuse. Sem commit ou push.


### 18/10/2026 — prioridades T001 e T008 executadas em escala controlada

- T001 primeiro alvo `validado` como controle A conhecido: separação |φ|≤√ε, φ=εy recupera o defeito −1/2 no CUE(2), com cotas explícitas para os dois trechos. Lema condicional para modelo de pares requer intensidade ponderada m(d)/d²→C e majorante de cauda; não estabelecido para L. Transferência e termos inferiores permanecem `em execução`/pendentes conforme R3.
- T008 `em execução`: recorrência racional de colisões identifica H_K e fecha a decomposição DD/DO/OD/OO. Sob existência/positividade da densidade já derivadas, provados f∉L² e crescimento pelo menos linear da energia finita; constantes não avaliadas, sem assíntota ajustada. A obstrução L² já aparece em fonte de Valbuena; leitura dirigida arquivada por commit e hash. Majorante quadrática e integrabilidade abaixo de2 anunciadas na fonte não auditadas; não tratá-las como lacunas estabelecidas.
- Declaração anterior à implementação e aos cálculos, posterior ao rascunho analítico (disclosure explícito), SHA7b895eab…; resultados em `results/eventos_concentracao_20261018/`. Cinco testes novos passaram; CPU4,701732s, parede4,669306s, teto60s. Quadraturas B a50 dígitos; identidades em Fraction para K≤4 e confronto independente K≤2. Sem Monte Carlo, enumeração de órbitas ou dados de zeros/MN/H-004.
- Notas: `teorias/EVENTOS_RAROS_CUE_20261018.md`, `teorias/SYRACUSE_COLISOES_20261018.md`. Registro T001/T008 atualizado. Sem afirmação de novidade, ponte direta, prova RH/Collatz, commit ou push.


### 19/10/2026 — T008: auditoria bibliográfica e energia condicionada

- Estado da derivação `validado` no escopo declarado; T008 `em execução`. Conferidas a contagem por fibras, a cota quadrática e a interpolação Lp no TeX arquivado de Valbuena; Tao Prop.1.14 permanece entrada externa. Nenhuma formalização Lean executada ou novidade estabelecida.
- Derivação A: qualquer evento E contido em custo total s tem Energia(E)<=2H(ell,s)/beta²<=4/beta². H é calculado por funções geradoras normalizadas, mantendo o custo fixado. A aplicação à janela central do projeto usa beta>=b_C/sqrt(ell) previamente derivada e dá O_C(ell), sem constante numérica para os limites individuais. O exemplo sem limites tem cota64ell; não transferida essa constante ao evento limitado.
- Consequência: suporte>=beta²*3^ell/4; não é cobertura total, minorante uniforme, distribuição de órbitas positivas ou ponte Riemann–Collatz. Não foi dividido coeficiente oscilatório pela probabilidade do evento.
- Declaração SHA55eb3458… antes de implementação e enumeração, após rascunho analítico. Comando `.venv/bin/python results/energia_condicionada_20261019/verificar.py`; dois testes passaram,35 momentos/69 eventos não vazios/1 vazio, aritmética exata. CPU0,416887s; parede0,420688s; teto30s. Sem rede nos testes, zeros reais/reservados, Monte Carlo, produção longa, commit ou push.
- Nota `teorias/SYRACUSE_ENERGIA_CONDICIONADA_20261019.md`; módulo `collatz/conditioned_energy.py`; manifesto e cópias em `results/energia_condicionada_20261019/`. Próximo alvo: separar esta cota agregada do requisito de cobertura e identificar o reforço necessário. R3 e termos inferiores de L inalterados.


### 19/10/2026 — estimativa adicional para cobertura de resíduos

- Formulação `em execução`, alvo ainda não demonstrado. Nota `teorias/SYRACUSE_COBERTURA_CRITERIO_20261019.md`: minorante relativa por filho p^{r+1}(a+j3^r)>=(eta/3)p^r(a), eta>0 uniforme nos filhos/classes para cada comprimento/custo/resolução. Com as duas classes iniciais positivas, dá cobertura por indução; uma constante universal eta não é necessária para mera positividade.
- Derivações elementares A: base módulo3 para ell+1<=s<=3^ell-2; critério alternativo de erro relativo máximo<1; limiar L1<2min(q). Exemplo com buracos satisfaz simultaneamente energia próxima de3/2 e mistura L1 exponencialmente pequena, mostrando o limite das cotas agregadas disponíveis.
- Identificada obstrução local: variar prefixos não vazios com um sufixo de r ramos fixo alcança no máximo dois dos três filhos da classe módulo3^r. Para preencher o terceiro, uma construção terá de combinar sufixos distintos ou outro mecanismo. Não é contraexemplo para a lei completa.
- Próximo alvo: identidades de reescrita de sufixos preservando custo e limites individuais, com controle de multiplicidade. Apenas formulação e álgebra finita nesta entrega; sem cálculo, dados novos, enumeração, alteração de protocolo, commit ou push. Novidade não estabelecida.


### 19/10/2026 — reescritas de custo e correção da ordem dos geradores

- Identificada troca de ordem nas duas notas novas de energia/cobertura: a composição cronológica usa limites crescentes2,6,18,...; a árvore inversa usa os decrescentes. Exemplo ell2/s4 separa as distribuições apesar de mesma contagem. Cópias anteriores preservadas com hashes em `results/reescritas_custo_20261019/antes/`; notas corrigidas explicitamente. Cota geral de energia e beta mantêm validade, scripts/declarações originais intactos.
- Derivações A: transferência(a,b)->(a+h,b-h) tem diferença3^q*2^{-(t+b)}*(2^h-1). Com folga bilateral2, h=-2,0,2 preenche os três filhos; multiplicidade<=3 transforma massa de palavras com folga em minorante por filho. A positividade uniforme dessa massa por classe continua alvo D.
- Obstrução A por valoração: nenhuma transferência adjacente não trivial, sob os limites corretos, preserva módulo3^{ell-1}. O último dígito requer reescritas coordenadas, mais longas ou outro mecanismo. Não refuta cobertura global.
- Declaração SHA497d2f9a… antes de implementação/enumeração, após derivação preliminar. `.venv/bin/python results/reescritas_custo_20261019/verificar.py`; dois testes passaram em3,67s, CPU3,996489s, parede4,194812s, teto30s. Inteiros/Fraction:34 perfis coincidem com generator_counts/tuple_oracle,1 vazio;1.005 triplas;150 classes/par com folga e676 sem, sem inferência assintótica dessas contagens.
- Nota `teorias/SYRACUSE_REESCRITAS_CUSTO_20261019.md`, módulo `collatz/affine_rewrites.py`, teste próprio, manifesto/cópias/log. Sem dados reais/reservados, órbitas positivas, produção extensa, revisão independente, novidade estabelecida, commit ou push. T008 permanece `em execução`.


### 19/10/2026 — blocos de três e último dígito

- Alvo local `validado` no escopo da identidade, sem revisão independente; T008 `em execução`. Família nas posições2–4 (1,1,9+d)/(3,5,3+d)/(2,8,1+d),0<=d<=45, tem custo comum e diferenças3^{ell-1} vezes unidades1,2 mod3. Preserva todos os dígitos anteriores para qualquer prefixo permitido e sufixo válido.
- A parcela H de grupos completos é exatamente repartida entre os três filhos. A estimativa ainda faltante é sua massa positiva por classe grossa sob o custo, não a média global. Provada também obstrução para bloco triplo inicial: no máximo dois pares por classe mod9, independentemente do custo.
- Declaração SHA9aa0de14… antes de implementação/enumeração; grade fixa i1..3 e S3..18. Exploração48 perfis/82 fibras de três filhos, CPU0,013794s; a identidade foi selecionada após consulta da grade, explicitamente exploratória. Dois testes posteriores passaram,164 aplicações afins independentes, CPU0,520697s. Inteiros/Fraction, teto30s em cada processo; sem ampliação, zeros ou órbitas positivas.
- Nota `teorias/SYRACUSE_ULTIMO_DIGITO_20261019.md`; módulos `collatz/block_rewrites.py` e `collatz/last_digit_rewrites.py`; testes/manifestos/tabelas em `results/blocos_tres_20261019/`. Próximo alvo: fórmula de contagem de H por custo e resíduo. Cobertura global e novidade não estabelecidas, sem commit ou push.


### 20/10/2026 — recorrência de H e falha de disponibilidade em caso central

- Derivação A: grupos Z_n(S,a) iniciados em módulo27 e transportados por Phi_e, com custo explícito; a contagem completa projetada P tem o mesmo transporte e semente diferente. Cada filho recebe exatamente Z; massa de H no pai=3Z. Função geradora escalar mostra H não vazia apenas para n+8<=S<=3^n-23.
- Resultado negativo `validado`: no caso n8/S16, H tem um grupo no pai971 mod2187; a palavra(1,1,1,1,1,1,1,9) está no pai299 e fora de H. Contagem existente confirma8 palavras nesse pai. Dos1.250 pais atingidos por4.684 palavras, apenas1 recebe H. Não generalizado a n arbitrariamente grande, outras famílias ou cobertura global.
- Declaração SHA90d565f5… após derivação e antes de implementação/enumeração. Comando `.venv/bin/python results/disponibilidade_familia_20261020/verificar.py`;2 testes passaram,25 perfis e2 bordas da semente, CPU0,573708s, parede0,583651s, teto30s, inteiros/Fraction. Tabela inclui casos sem H; grade não ampliada para perseguir sucesso.
- Nota `teorias/SYRACUSE_DISPONIBILIDADE_20261020.md`, módulo `collatz/family_availability.py`, teste e artefatos próprios. T008 continua `em execução`; próximo alvo algébrico é comparar semente completa e grupos equilibrados, preservando custo. Sem novos zeros, dados reservados, órbitas positivas, novidade estabelecida, commit ou push.


### 20/10/2026 — semente máxima e reescrita com transferência de custo

- Resultado restrito `validado`, T008 `em execução`: para prefixos4 de mesmo custo e sufixo fixo, capacidade máxima=min das3 contagens finas. Catálogo disjunto de2.382 grupos,7.146 palavras dentre11.664, restante4.518. Transporte positivo preserva inclusão em contagens completas e domina H.
- Na mesma grade25 perfis, n8/S16 tem560 pais completos,139 com grupo máximo transportado e421 sem. Primeira classe limite da grade n5/S9/pai47 com contagens(1,1,1), nenhuma tripla restrita ao prefixo4. Declaração SHAef15068b… antes da implementação;2 testes passaram, CPU3,152709s, parede3,276699s, teto30s. Tabelas/catálogo em `results/semente_completa_20261020/`.
- Após o diagnóstico, derivada família(1,1,3,1,3+d)/(2,2,1,1,3+d)/(1,2,3,2,1+d),0<=d<=159. Numeradores331,493,655, passo162=2*81. Prefixo/sufixo compensam2 unidades de custo no caso base; após qualquer sufixo válido os3 últimos filhos permanecem equilibrados. Disponibilidade por classe não provada.
- Declaração separada SHA68e419a4… registra seleção pós-exploração.2 testes passaram,9 aplicações exatas, CPU1,626740s, parede2,175537s, teto30s. Artefatos em `results/cinco_expoentes_20261020/`; código e testes novos, anteriores preservados. Sem zeros, órbitas positivas, execução extensa, novidade estabelecida, commit ou push.
- Nota `teorias/SYRACUSE_SEMENTE_COMPLETA_20261020.md`: derivada a recorrência vetorial dos3 filhos com permutações por expoente final; ausências finais são a interseção das ausências das parcelas. Próximo alvo é complementaridade de sufixos/custos, não exigir equilíbrio isolado de cada parcela. As condições uniformes e a cobertura dos pais grossos continuam abertas.


### 20/10/2026 — complementaridade: três parcelas e custo acoplado

- Diagnóstico finito `validado`, T008 `em execução`: recorrência vetorial exata dos3 filhos, interseção de ausências e menor cobertura implementadas. Em8.598 pais/25 perfis, n8/S16 tem457 casos de uma parcela,102 de duas,1 de três e690 incompletos. Primeira necessidade de3 na grade: n8/S15/pai1196, expoentes1,5,7, vetores unitários distintos. Não generalizado a regra universal desses expoentes.
- Derivações A: predecessor bruto c_{e+2}=4c_e+1; período do pai R=3^{n-2}; e->e+2R repete pai e roda filho, mas muda o custo em2R. Três rotações exigem custo exponencial, indisponível na faixa central para n grande. Mistura por período completo não fecha a estimativa.
- Derivação A adicional sem nova enumeração: preenchimento do último expoente, até S+delta<=C_n+n-1, injeta palavras e dá N_n(S+delta,2^{-delta}x)>=N_n(S,x). Cobertura de um custo inicial implica cobertura dos seguintes nessa faixa; nenhuma prova do custo inicial obtida.
- Declaração SHAff0972ab… antes de implementação/verificação. `.venv/bin/python results/complementaridade_20261020/verificar.py`;2 testes passaram,8.598 pais e16 órbitas algébricas, CPU1,543455s, parede1,553696s, teto30s. Sem nova faixa de comprimentos, zeros reais/reservados, órbitas positivas, aleatoriedade, novidade estabelecida, commit ou push.
- Nota `teorias/SYRACUSE_COMPLEMENTARIDADE_20261020.md`, módulo `collatz/child_complementarity.py`, teste, manifestos/cópias/tabelas. Próximo alvo é o controle de ausências ao longo de órbita e custo, não tratar período ou equilíbrio médio como preenchimento de pior classe. Riemann mantém os alvos anteriores.


### 25/10/2026 — política inversa e cobertura uniforme

Derivação A com certificado finito: todas as unidades módulo 3^n são atingidas, para n>=4 e custo total L(n)<=S<=2*3^{n-1}+n-1, onde L(n)=3n+4+((n-4) mod4). Em particular S>=3n+7 é suficiente dentro desse limite superior. A prova combina a base de54 classes, uma política de quatro ramos inversos de custo máximo12 e indução; melhora o limite preliminar4n. Nota [cobertura uniforme](../teorias/SYRACUSE_COBERTURA_UNIFORME_20261025.md).

Três testes passaram:240 políticas contra2.072 caminhos independentes,13.068 palavras construídas exatamente em todas as classes dos comprimentos4–8 e13.703 desigualdades de preenchimento. Exploração CPU0,038849s; verificação CPU2,218014s. Declaração e adendo preservam a seleção do bloco4 após exploração. Artefatos em `results/politica_inversa_20261025/`.

T008 continua `em execução`: a faixa central S=2n+O(sqrt(n)) permanece aberta. Não é convergência de órbitas positivas, ligação com RH ou novidade estabelecida. Próximo alvo: comparar com a literatura de ramos inversos e estudar analiticamente a razão entre pior custo e comprimento antes de ampliar enumerações. Revisão independente pendente.

### 25/10/2026 — custo médio, obstrução combinatória e alvo por potencial

Derivações A sem nova enumeração: mu_{r+s}<=mu_r+mu_s; existe lambda=lim mu_r/r=inf mu_r/r, com a_*<=lambda<=3, onde a_* log a_*−(a_*−1)log(a_*−1)=log3 e8/5<a_*<5/3. A condição necessária binom(m,r)>=3^r prova que nenhum bloco de1–4 passos pode ter custo máximo<=2r; para5 passos essa obstrução de cardinalidade desaparece, sem provar viabilidade. Nota [limite de custo e potencial](../teorias/SYRACUSE_LIMITE_CUSTO_20261025.md).

Novo alvo formulado: potencial limitado V e ramos escolhidos com e+V(J_e(x))−V(x)<=2−eta. Um certificado com eta>0 daria custo médio abaixo de2; nenhum foi encontrado ou buscado nesta entrega. Se V é constante em classes mod3^h, a verificação exige as classes mod3^{h+1}, preservando o dígito necessário à inversão.

Wirsching preliminar, páginas4–5, relido com hash conferido: o critério de densidade requer minorante relativa à média na faixa central, não apenas presença em cada classe. Tradução exata entre Elka e o custo limitado, cobertura central, multiplicidades e novidade seguem abertas. Próximo trabalho: examinar potenciais simples e essa tradução antes de nova CPU; qualquer busca finita deve ter declaração e orçamento. Frente Riemann preservada.

### 25/10/2026 — verificação para consolidação e publicação

- Verificação dos11 arquivos de testes novos de Collatz e momentos negativos:25 testes passaram em28,55s (`.venv/bin/python -m pytest -q` com seleção explícita dos arquivos `test_collatz_affine_rewrites`, `test_collatz_balanced_seed`, `test_collatz_child_complementarity`, `test_collatz_collision_energy`, `test_collatz_conditioned_energy`, `test_collatz_family_availability`, `test_collatz_five_blocks`, `test_collatz_inverse_cost_policy`, `test_collatz_three_blocks`, `test_negative_moments_polar_profile` e `test_negative_moments_rare_pairs` em `tests/`). Não é execução integral da suíte nem experimento novo.
- Consolidação solicitada pelo usuário: código, notas, declarações e artefatos acumulados; inclui os anexos `HUTRKGobAAAMnI5.jpeg` e `paper2.pdf`, já preparados no índice. Fontes de terceiros ignoradas pelo `.gitignore` não foram forçadas ao versionamento.
- As limitações científicas permanecem: cobertura central e minorante de multiplicidades abertas; potencial apenas formulado; novidade e ligação direta Collatz–Riemann não estabelecidas.

### 22/11/2026 — leitura inicial da arquitetura da prova de Alpöge

- Comunicado Lean/Mathlib, nota de Alpöge, resumo de verificação de Sutherland e trechos de duas exposições consultados. A verificação formal é externa: não executamos o Lean ou auditamos a árvore de dependências. A versão do registro do MIT consultada era de 04:35 UTC; algumas checagens do export permaneciam em andamento.
- Mapa em `docs/ARQUITETURA_ALPOGE_20261122.md`: soma suavizada G, redução unilateral em janelas, desigualdade (M), theta/reticulados e equação funcional. Exposição para ζ não prova (M) integralmente; foi registrada uma aparente divergência de notação de janelas entre trechos do outline, pendente de conferência.
- Estado: leitura inicial `em execução`. Pendente conferir a redução analítica e mapear as hipóteses dos nossos resultados. RH não implica simplicidade; resultados sobre momentos negativos, Hamiltonianos e Collatz não foram reclassificados. Sem cálculo novo, alteração de protocolos ou commit.

### 22/11/2026 — redução analítica e matriz de dependências

- Leitura dirigida da exposição para ζ, §I.1 e Parte II §1: quantificadores das janelas, transformada de Mellin, cancelamento em s=1, polo de multiplicidade m e mecanismo de concentração das derivadas. A estimativa de concentração com constantes e o código Lean permanecem sem auditoria independente; não reivindicamos nova prova do lema.
- Matriz localizada em `docs/ALPOGE_REDUCAO_MATRIZ_HIPOTESES_20261122.md`: RH/GRH reportadas externamente podem fundamentar hipóteses de localização no escopo Dirichlet; permanecem simplicidade onde necessária, H-tab não certificada, F5/J1, confiança e revisão dos certificados, e as estimativas dos momentos. A documentação mais recente §§II.23–II.24 já inclui a camada do estimador registrado condicionada a H-tab; C2 integral continua não certificado.
- Sem dados novos, experimentos, reclassificação automática ou modificação de protocolos. `em execução`: próxima tarefa é conferir concentração/seleção do polo e rastrear declarações Lean.

### 22/11/2026 — alvos para Hamiltoniano e Collatz

- Formulada em `docs/PONTES_HAMILTONIANO_COLLATZ_20261122.md` uma conexão necessária entre a soma suavizada G e um traço de resolvente autoadjunto, sob RH e com o resto trivial. A matriz diagonal com zeros é controle tautológico; um candidato precisa ser definido independentemente dos zeros e ter domínio, traço e espectro justificados.
- Para T em Z₂, a conjugação ao deslocamento dá #Fix(T^n)=2^n e zeta periódica formal 1/(1−2z); não é a contagem de ciclos inteiros positivos. Formulado alvo de peso aritmético e controle finito T versus deslocamento, com definição e declaração prévias.
- Frentes `em execução`: resta conferir R_triv e fundamentar os operadores; nenhum experimento, nova ponte estabelecida ou alteração dos protocolos.

### 22/11/2026 — núcleo de primos e peso aritmético: primeiro cálculo

- Derivação em `docs/ATAQUE_OPERADOR_PESO_ARITMETICO_20261122.md`: resto trivial R(x)=-Σ x^(-2k)/[2k(2k+1)], expressão fechada e cauda explícita. Sob RH/fórmula explícita, K é positivo e gera uma realização cíclica com grupo unitário e gerador autoadjunto por Stone. A multiplicidade de zeros entra nas massas, não na multiplicidade espectral cíclica; nenhuma geometria física foi obtida. Antecedentes de Suzuki/Weil identificados, leitura integral pendente; novidade não estabelecida.
- Collatz: pontos periódicos racionais exatos e peso multiplicativo denom(x)^(-s). Denominador é invariante nas órbitas periódicas dos dois mapas estudados; Z2_T(1)=4, Z2_S(1)=20/9, contra4 pontos em ambos sem peso. A seleção de inteiros no limite s→∞ não trata divergência de trajetórias.
- Declaração anterior SHA00a66149... em `results/hamiltoniano_collatz_20261122/`. Runner `.venv/bin/python results/hamiltoniano_collatz_20261122/executar.py`:3 testes passaram em0,40s; CPU acumulada0,982002s, parede1,108816s.1.020 pontos de períodos1–8; resto comparado a60 dígitos; Gram6×6 diagnóstico PSD, menor autovalor0,01722477 (sem certificado intervalar). Sem dados de zeros.
- Primeira chamada falhou por import local de collatz antes de calcular; corrigido só caminho do runner, mantidos escopo e método. Manifesto guarda fontes, cópias e saídas com hashes conferidos. Próximos alvos: geometria/dinâmica do gerador e operador de transferência do peso; frentes `em execução`, sem commit/push.

### 22/11/2026 — domínios do Hamiltoniano e transferência de denominadores

- Derivação A sob as hipóteses do núcleo: v_t fora de D(H), expansão K(0)-K(h)=h log(1/h)/2+(1-gamma-log(2pi))h/2+O(h²log(1/h)), domínio suavizado essencialmente autoadjunto com H v_f=i v_{f'}. O gerador assinado não é limitado inferiormente; |H| e a restrição par têm interpretação espectral, sem geometria física definida.
- Derivações A incondicionais de Collatz: peso d(x)^(-s), s>0, não tem extensão contínua a Z₂ e os valores racionais não determinam uma classe de Haar. Em ℓ² dos racionais 2-ádicos, L_s tem norma sqrt2 e não é compacto para todo s>=0; setor dos inteiros fornece infinitas testemunhas. A soma diagonal periódica é Z_n(s), mas não um traço de classe de traço ou determinante usual.
- Nota `docs/DOMINIOS_OPERADORES_20261122.md`; código `collatz/denominator_transfer.py`. Declaração SHA880770ff… em `results/dominios_operadores_20261122/`, antes da implementação. Comando `.venv/bin/python results/dominios_operadores_20261122/executar.py`;4 testes passaram em0,12s, CPU acumulada0,693161s, parede0,911943s, teto30s. Fraction e mpmath80; diagnóstico numérico não intervalar. Sem zeros, novos períodos ou enumeração de trajetórias positivas.
- Hashes das duas rodadas conferidos, fontes anteriores preservadas. Próximos alvos: geometria/energia positiva para H e medida/peso que controle o setor inteiro sem mudar silenciosamente a dinâmica; `em execução`, nenhuma novidade estabelecida, commit ou push.

### 24/11/2026 — loop de estudo: BBM, Sierra-Laguna e altura de Weil em Collatz

- Mineração dirigida via Scientific Literature / arXiv: resgatados os modelos de BBM (arXiv:1703.05326), a objeção funcional de Bellissard (arXiv:1704.02644) e a regularização $xp$ de Sierra & Rodríguez-Laguna (arXiv:1102.5356).
- Derivação A e verificação B em BBM: as autofunções nominais $\psi_z(x) = -\zeta(z, x+1)$ para $\mathrm{Re}(z)=1/2$ apresentam densidade $|\psi_z(x)|^2 \sim (x+1)/|z-1|^2$ por Euler-Maclaurin. A norma em $L^2(0, \infty)$ diverge quadraticamente como $X^2/(2|z-1|^2)$. A 60 dígitos com mpmath, o erro relativo converge a zero ($4.99 \times 10^{-6}$ para $x=10^5$). Confirmado que $\psi_z \notin L^2(0, \infty)$, excluindo autoestados discretos no espaço de Hilbert padrão sem métrica adicional.
- Derivação A e verificação B em Sierra-Laguna: solução exata $\psi_E(p) = (p+\ell_p^2/p)^{-1/2}(p^2+\ell_p^2)^{-iE/2}$ verificada com resíduo de EDO $< 1.25 \times 10^{-60}$. Com fronteiras fixas $[p_{\min}, p_{\max}]$, o espectro gerado é estritamente equidistante, provando que a regularização requer fronteiras dinâmicas para o termo de Weyl e não produz flutuações aritméticas sem impor a fase de $\zeta$ de antemão.
- Derivação A e módulo `collatz/height_transfer.py`: o peso de altura de Weil $w_\alpha(x) = \max(|p|, |q|)^{-\alpha}$ decai como $k^{-\alpha}$ na sequência de inteiros, sanando a ausência de decaimento que bloqueava a compacidade no peso por denominadores. Finitude de Northcott verificada com 27 estados para $H \le 5$ e 83 estados para $H \le 10$.
- Declaração SHA61eda673... em `results/loop_estudo_20261124/`. Runner `.venv/bin/python results/loop_estudo_20261124/executar.py`: 5 testes passaram em 0.44s; CPU acumulada 1.246221s, parede 1.35s, teto 30s. Sem dados de zeros como entrada de operadores.
- Nota `docs/LOOP_ESTUDO_HAMILTONIANO_COLLATZ_20261124.md`. Próximos alvos: discretizações com condições de contorno de Berry-Keating e cálculo do raio espectral truncado de $\mathcal{L}_\alpha$ em Collatz. Frentes `em execução`, sem commit ou push.

### 24/11/2026 — loop de estudo iteração 2: gap espectral de Collatz e falsificação de resolvente em $H_{SR}$

- Derivação A e teste numérico B em Collatz: no subespaço projetado $\mathcal{S}_{10}$ (83 estados com altura $H \le 10$), os autovalores de $M_{10}(\alpha)$ para $\alpha \in \{0.5, 1.0, 2.0\}$ decompõem-se exatamente em círculos concêntricos correspondentes aos ciclos periódicos racionais. Raio espectral $\rho = 1.0$ fixado pelos pontos triviais $0$ e $-1$. Gap espectral exato $g(\alpha) = 1 - 2^{-\alpha / 2}$ (verificado: $0.15910358$ para $\alpha=0.5$; $0.29289322$ para $\alpha=1.0$; $0.50000000$ para $\alpha=2.0$). Traços das potências $\mathrm{Tr}(M^n)$ conferidos contra a soma analítica dos ciclos periódicos.
- Teste do traço de resolvente B:
  - Controle tautológico $H_{\text{diag}}$ com 1.000 zeros reproduz o núcleo exato de primos $K(t)$ com resíduo $< 4.1 \times 10^{-6}$ para todos os $t \in [0.2, 2.0]$ (erro atribuível exclusivamente à cauda finita dos zeros $\gamma > 749$).
  - Candidato $H_{SR}$ (Sierra-Laguna) em reticulado conformal $N=300, L=5$ gera 23 modos espúrios no gap infravermelho $[0, \gamma_1]$, com espaçamento $\Delta E \approx \pi / L \approx 0.62$, produzindo um erro de ordem $\mathcal{O}(1)$ no traço de resolvente ($T_{SR}(0.5) \approx 3.85$ vs $K(0.5) \approx 0.006$). Demonstração de que a regularização $xp$ requer confinamento infravermelho obrigatório.
- Declaração SHA856fdadc... em `results/loop_estudo_it2_20261124/`. Runner `.venv/bin/python results/loop_estudo_it2_20261124/executar.py`: 3 testes passaram em 0.55s; CPU acumulada 1.931461s, parede 2.05s, teto 30s. Zeros usados unicamente no controle tautológico de calibração.
- Nota `docs/LOOP_ESTUDO_IT2_ESPECTRO_COLLATZ_RESOLVENTE_20261124.md`. Próximos alvos: potenciais de parede dura para confinamento de $H_{SR}$ e determinantes de Fredholm truncados de Collatz. Frentes `em execução`, sem commit ou push.

### 24/11/2026 — loop de estudo iteração 3: certificação da ponte analítica Collatz–$\zeta$ (Wirsching–Tavares)

- Derivação A da representação de Mellin para a soma de dilatação de predecessores de Collatz $P(s) = \sum_{i=0}^\infty \log(1 - e^{-2 \cdot 3^i s})$. O kernel $\log(1 - e^{-2x})$ tem transformada $\tilde{f}(w) = - 2^{-w} \Gamma(w) \zeta(1+w)$, e a dilatação base 3 produz polos simples em $w_n = - i \tau_n = - 2\pi i n / \log 3$.
- Teorema do coeficiente de Fourier A: $c_n = - \frac{2^{i\tau_n}}{\log 3} \Gamma(-i\tau_n) \zeta(1 - i\tau_n) = \frac{2^{i\tau_n}}{2\pi i n} \Gamma(1 - i\tau_n) \zeta(1 - i\tau_n)$. O decaimento super-exponencial $|c_{n+1}|/|c_n| \approx \exp(-\pi^2 / \log 3) \approx 1.25 \times 10^{-4}$ decorre da assíntota de Stirling de $\Gamma$ na reta imaginária, fazendo com que o primeiro harmônico domine a oscilação por quatro ordens de grandeza. A não-anulação decorre do teorema clássico da região livre de zeros de $\zeta(s)$ em $\mathrm{Re}(s) = 1$.
- Módulo `collatz/wirsching_mellin.py` e verificação B: a 40 dígitos de precisão com mpmath, $P(s) - P(3s)$ coincide com $\log(1 - e^{-2s})$ com erro $< 10^{-39}$, e $P_0(s) - P_0(3s)$ coincide com $\log s + \log 2$ com erro $< 10^{-38}$.
- Teste numérico de sobreposição B: amostragem de 100 pontos ao longo de um período logarítmico em $s = 10^{-12}$ produziu $c_{1, \text{num}} = 0.000104686232668 \times e^{2.4185456 i}$ contra o valor teórico $c_{1, \text{theo}} = 0.000104686232582 \times e^{2.4185456 i}$ previsto a partir de $\zeta(1 - i \tau_1)$. Erro relativo de $1.49 \times 10^{-9}$ (concordância rigorosa de 9 dígitos significativos em módulo e argumento).
- Declaração SHA3ac1b992... em `results/loop_estudo_it3_20261124/`. Runner `.venv/bin/python results/loop_estudo_it3_20261124/executar.py`: 4 testes passaram em 0.58s; CPU acumulada 1.487512s, parede 1.62s, teto 30s. Sem dados de zeros reais como entrada.
- Nota `docs/LOOP_ESTUDO_IT3_CONEXAO_COLLATZ_RIEMANN_20261124.md`. Matriz geral de literatura em `docs/MATRIZ_HIPOTESES_BIBLIOGRAFICAS_RIEMANN_COLLATZ.md`. Frentes `em execução`, sem commit ou push.

### 28/11/2026 — loop de estudo iteração 4: contagens discretas finitas vs. modulação de $\zeta$ e assimetria modular

- Derivação A em `docs/LOOP_ESTUDO_IT4_COLLATZ_DISCRETO_ZETA_20261128.md`: ligação exata entre o polinômio gerador finito `cost_counts(L, K_max)` e a soma de dilatação finita $P_L(s) = \log Q_L(e^{-s}) + L \log(1-e^{-s})$. Inclusão dos polos negativos de Mellin em $w=-1,-2,-4$ ($+s/2 - s^2/48 + s^4/14400$), observando que o termo cúbico $s^3$ anula-se identicamente pelo zero trivial $\zeta(-2) = 0$.
- Verificação B da transição combinatória discreta ($s_0 = 0.002$, $L = 4 \ldots 10$): sob o parâmetro adimensional $\Lambda_L = 2 \cdot 3^L s_0$, o erro relativo de $c_{1, L}$ em relação a $c_{1, \text{theo}}$ de $\zeta(1 - 2\pi i / \log 3)$ cai de $8.28 \times 10^1$ ($L=6, \Lambda_6=2.92$) para $1.49 \times 10^{-1}$ ($L=7, \Lambda_7=8.75$), trava em $1.93 \times 10^{-9}$ ($L=8, \Lambda_8=26.24$) e alcança $5.17 \times 10^{-12}$ ($L=9$) e $3.27 \times 10^{-12}$ ($L=10$, 59.039 coeficientes inteiros exatos).
- Derivação A e verificação B em `generator_counts(5, 237)`: múltiplos de $3$ têm contagem identicamente nula; a assimetria relativa entre as unidades $1, 2 \pmod 3$ ponderada por $e^{-ks}$ coincide exatamente com $\tanh(s/2)$ (erro $\le 5.74 \times 10^{-16}$ em $s \in \{0.1, 0.02, 0.005\}$). Desvios máximos registrados para módulo $9$ e $27$.
- Código `collatz/wirsching_mellin.py` estendido e testado em `tests/test_loop_estudo_it4_20261128.py`. Declaração SHA33fc6b5a... em `results/loop_estudo_it4_20261128/`. Runner `.venv/bin/python results/loop_estudo_it4_20261128/executar.py`: 3 testes passaram em 0.51s; CPU acumulada 2.547657s, teto 30s.
- Próximo alvo: confinamento infravermelho no Hamiltoniano $H_{SR}$ (Opção B) e extensão do estudo de concentração na frente analítica de RH. Frentes `em execução`, sem commit ou push.


## Organização temática e biblioteca dirigida — 28/11/2026

Navegação implantada em `PESQUISA.md` e `pesquisa/` (Collatz, Riemann, física e pontes); catálogo de cinco acervos em `biblioteca/`, com plano de leitura histórica e ficha. Busca web localizou fonte primária Doeblin–Fortet (1937), ainda não lida nesta rodada. Não houve download integral de acervos, importação de código externo ou experimento científico. Migração física permanece pendente: caminhos congelados e originais preservados. Plano em `organizacao/PLANO_REORGANIZACAO.md`; inventário estrutural em JSON. README e Dashboard ligados à nova entrada.


## Loop dirigido de literatura — 28/11/2026

Criados protocolo, fila de sete alvos e instrução de retomada em `biblioteca/loop/`. R000 realizou triagem web e leitura parcial da introdução do relatório Gaubert–Gunawardena de 1999 (edição distinta da publicação de 2004), além de metadados Doeblin–Fortet (1937). Nenhuma aplicação teórica concluída. Próximo alvo L01: fechamento do operador de decisão na resolução modular e conferência das hipóteses. Revisão bibliográfica `em execução`; não existe tarefa automática em segundo plano. Biblioteca, pesquisa e organização incluídas no índice do Dashboard. Sem experimento científico.


## Equipe para revisão de literatura — 28/11/2026

Duas tarefas de leitura e formulação delegadas a subagentes desta sessão, sem experimentos. Revisão de minorantes registrada em `biblioteca/loop/rodadas/R001_REVISAO_PARALELA.md`. Instalação Prime Agent Studio OpenRouter localizada e README consultado; missão de uma rodada em `biblioteca/loop/equipe/`, sem alterar configuração ou iniciar chamadas externas. Cotas e gratuidade dependem de modelo/conta; não foram verificadas na conta. Acordo entre agentes não valida uma hipótese.


## Modelos gratuitos do Studio — 28/11/2026

Catálogo público OpenRouter consultado; quatro IDs com preço zero e ferramentas acrescentados à configuração pessoal do Prime Studio (ERNIE 5.5 Flash, Nemotron 3.5 Super VL, Particle-1 e Flint). Padrão Nemotron 3 Ultra e configurações anteriores preservados; backup privado local. Metadados públicos em `biblioteca/loop/equipe/MODELOS_20261128.json`. Nenhuma chamada de inferência nem tarefa externa iniciada; atribuição dos papéis e teste funcional pendentes.


## R002 — rodada externa iniciada no Prime Studio — 28/11/2026

Tarefa aceita pelo Studio em modo equipe manual; estado inicial `planning`, não conclusão. Supervisor Nemotron 3 Ultra, Analysis ERNIE 5.5 Flash e Reviewer Gemma 4 configurados gratuitos sem fallback; Coding desabilitado, todos canWrite=false. Sandbox habilitado; workspace separado com cinco notas copiadas e hashes em `biblioteca/loop/rodadas/prime_R002_20261128/manifesto.json`. Monitor local coleta eventos redigidos pelo Studio, estado e resultado; limite de parede 900s e cancelamento ao atingir o teto. A restrição de 12 consultas é instrução da missão, não contador externo certificado. Nenhuma hipótese validada por ter sido enviada à equipe. Consultar `estado.json`/`fim.json` para o estado real.


## R002 — encerrada com falha operacional — 28/11/2026

Monitor registrou erro em 186,8s; nove filhos tentados com divergências de modelo e cancelamentos não confirmados. Revisão acionou cancelamento da sessão; Studio confirmou running=false e busy=false. Aliases fora da seleção gratuita foram tentados: custo zero não demonstrado, faturamento não conferido. Sem resultado científico revisado. Loop externo suspenso até correção da admissão e encerramento de filhos. Registro: `biblioteca/loop/rodadas/prime_R002_20261128/RESULTADO.md`.
