# Estado atual do projeto — ponto de retomada (28/11/2026)

Documento de entrada para quem retoma o trabalho (pessoa ou agente). Resume onde o projeto está, o que está congelado,
quais regras seguir e qual é a próxima tarefa. Os detalhes ficam nos documentos citados; em conflito, eles prevalecem.
Versão anterior (24/11/2026) no histórico do git.

## Loop de Estudo e Verificação — Iteração 4 (28/11/2026)

**Contagens Discretas Finitas de Collatz e Modulação por $\zeta$:** [nota da iteração 4](LOOP_ESTUDO_IT4_COLLATZ_DISCRETO_ZETA_20261128.md).
1. *Transição Combinatória [A / B]:* Conectado o polinômio discreto exato `cost_counts(L, K_max)` ao produto finito $P_L(s)$ com polos de Mellin em $w=-1, -2, -4$ (termo $s^3$ nulo pelo zero trivial $\zeta(-2)=0$). Para $s_0 = 0.002$, a oscilação de Fourier extraída dos inteiros finitos trava na assinatura de $\zeta(1 - 2\pi i / \log 3)$ assim que $2 \cdot 3^L s_0 \gtrsim 26$ ($L \ge 8$), atingindo erro relativo de **$3.27 \times 10^{-12}$** (11 dígitos significativos) em $L=10$.
2. *Assimetria Modular [A / B]:* Em `generator_counts(5, 237)`, múltiplos de $3$ têm contagem nula e a assimetria ponderada por $e^{-ks}$ das unidades $1, 2 \pmod 3$ coincide exatamente com $\tanh(s/2)$ (erro $\le 5.74 \times 10^{-16}$).
3. Três testes passaram em 0.51s, CPU 2.548s. Artefatos em `results/loop_estudo_it4_20261128/`. Próximo alvo: confinamento infravermelho no Hamiltoniano $H_{SR}$ ou auditoria analítica das constantes da redução de Alpöge.

## Loop de Estudo e Verificação — Iteração 3 (24/11/2026)

**Ponte Analítica Exata Collatz–$\zeta$ (Wirsching–Tavares):** [nota da iteração 3](LOOP_ESTUDO_IT3_CONEXAO_COLLATZ_RIEMANN_20261124.md); [matriz bibliográfica](MATRIZ_HIPOTESES_BIBLIOGRAFICAS_RIEMANN_COLLATZ.md).
1. *Derivação Analítica [A]:* Demonstração formal de que o produto gerador de dilatação de predecessores de Collatz $P(s) = \sum_{i=0}^\infty \log(1 - e^{-2 \cdot 3^i s})$ possui transformada de Mellin dada por $\tilde{f}(w) = -2^{-w}\Gamma(w)\zeta(1+w)$. Os polos de dilatação $w_n = -2\pi i n / \log 3$ produzem oscilações log-periódicas cujos coeficientes de Fourier dependem em forma fechada da **função zeta de Riemann** na reta $\mathrm{Re}(s)=1$: $c_n = - \frac{2^{i\tau_n}}{\log 3} \Gamma(-i\tau_n) \zeta(1 - i\tau_n)$.
2. *Certificação Numérica [B]:* A 40 dígitos com mpmath, a projeção numérica de Fourier ao longo do ciclo de dilatação produziu $c_{1, \text{num}} = 0.000104686232668 \times e^{2.4185456 i}$ contra o valor teórico $c_{1, \text{theo}} = 0.000104686232582 \times e^{2.4185456 i}$, alcançando **9 dígitos de concordância exata** (erro relativo de $1.49 \times 10^{-9}$).
3. Quatro testes passaram em 0.58s, CPU 1.488s. Artefatos em `results/loop_estudo_it3_20261124/`.

## Loop de Estudo e Verificação — Iteração 2 (24/11/2026)

**Espectro Cíclico de Collatz e Falsificação de Resolvente em $H_{SR}$:** [nota da iteração 2](LOOP_ESTUDO_IT2_ESPECTRO_COLLATZ_RESOLVENTE_20261124.md).
1. *Frente Collatz:* Demonstração analítica e numérica de que o operador de transferência truncado $M_B(\alpha)$ com peso de altura de Weil decompõe-se exatamente em círculos concêntricos correspondentes aos ciclos periódicos racionais. Raio espectral $\rho = 1.0$ e gap espectral exato $g(\alpha) = 1 - 2^{-\alpha / 2}$ (0.1591 para $\alpha=0.5$; 0.2929 para $\alpha=1.0$; 0.5000 para $\alpha=2.0$). Traços de potências $\mathrm{Tr}(M^n)$ conferidos analiticamente.
2. *Frente Hamiltoniano:* O controle tautológico $H_{\text{diag}}$ com 1.000 zeros reproduz o núcleo de primos $K(t)$ com precisão de 6 casas decimais (erro $< 4.1 \times 10^{-6}$ para $t \in [0.2, 2.0]$). A discretização ingênua de Sierra–Rodríguez-Laguna $H_{SR}$ foi falsificada pelo teste do resolvente: gera 23 modos espúrios no gap $[0, \gamma_1]$, produzindo erro de ordem $\mathcal{O}(1)$ e demonstrando a necessidade mandatória de um potencial de confinamento no regime infravermelho.
3. Três testes passaram em 0.55s, CPU 1.931s. Artefatos em `results/loop_estudo_it2_20261124/`.

## Loop de Estudo e Verificação — 24/11/2026

**Auditoria de Modelos Históricos e Restauração de Compacidade:** [nota do loop](LOOP_ESTUDO_HAMILTONIANO_COLLATZ_20261124.md).
1. *Hamiltoniano BBM (arXiv:1703.05326):* Provada e quantificada numericamente a divergência da norma $L^2(0, \infty)$ das autofunções nominais $\psi_z(x) = -\zeta(z, x+1)$. A densidade assintótica cresce como $(x+1)/|z-1|^2$ (Euler-Maclaurin), gerando divergência quadrática da norma parcial ($X^2 / (2|z-1|^2)$), o que exclui autoestados no espaço padrão sem uma métrica completada que preserve o espectro pontual.
2. *Modelo Sierra–Rodríguez-Laguna (arXiv:1102.5356):* Solução exata $\psi_E(p) = (p+\ell_p^2/p)^{-1/2}(p^2+\ell_p^2)^{-iE/2}$ verificada com resíduo de EDO $< 1.25 \times 10^{-60}$. Com fronteiras fixas, o espectro é puramente equidistante, demonstrando que a regularização requer fronteiras dinâmicas dependentes de energia para gerar o termo de Weyl e não produz flutuações aritméticas sem impor a fase de $\zeta$.
3. *Collatz com Altura de Weil:* O peso $w_\alpha(x) = \max(|p|, |q|)^{-\alpha}$ decai como $k^{-\alpha}$ nos inteiros, superando a obstrução de compacidade identificada na rodada anterior para pesos baseados apenas no denominador. Finitude de Northcott verificada (27 estados para $H \le 5$, 83 estados para $H \le 10$).
4. Cinco testes passaram em 0.44s, CPU 1.246s. Artefatos em `results/loop_estudo_20261124/`. Próximos alvos: discretizações não-locais de $xp$ e cálculo do raio espectral truncado de $\mathcal{L}_\alpha$ em Collatz.

## Prova formal de RH: leitura de arquitetura — 22/11/2026

**Domínios e obstruções:** [gerador e transferência aritmética](DOMINIOS_OPERADORES_20261122.md). Sob as hipóteses do núcleo, os vetores básicos não estão em D(H); vetores suavizados fornecem domínio denso essencialmente autoadjunto com H v_f=i v_{f'}. Em Collatz, o peso de denominadores não tem extensão contínua a Z₂; em ℓ²(Q∩Z₂) há transferência limitada de norma sqrt2, mas não compacta por um setor infinito de inteiros. Logo a zeta periódica não é automaticamente determinante de Fredholm desse operador. Quatro testes passaram, CPU0,693s. Próximo alvo: geometria/energia positiva para H e escolha fundamentada de medida/peso que trate também inteiros para Collatz.

**Duas frentes de aplicação:** [Hamiltoniano e Collatz](PONTES_HAMILTONIANO_COLLATZ_20261122.md). A soma suavizada G leva, sob RH e com resto trivial, a um traço de resolvente como teste de candidatos autoadjuntos; uma diagonal com zeros é controle tautológico. Para Collatz em Z₂, a zeta periódica sem pesos é 1/(1−2z); a pergunta aberta exige um peso aritmético e um espaço especificados. Sem experimento nem ponte estabelecida.

**Avanço executado:** [núcleo de primos e denominadores de Collatz](ATAQUE_OPERADOR_PESO_ARITMETICO_20261122.md). Resto trivial fechado por série/expressão exata; sob RH o núcleo é positivo e permite uma realização cíclica com gerador autoadjunto. Multiplicidades aparecem nas massas, não automaticamente nos autoespaços; geometria física ainda aberta e antecedentes de Suzuki identificados. Peso multiplicativo de denominador distingue T de S já no período2:4 contra20/9. Três testes passaram,1.020 pontos racionais, CPU0,982s, sem zeros reais como entrada. A zeta ponderada tem domínio inicial |z|<1/2 para s>=0; operador de transferência e seleção global de inteiros ainda abertos.

Alpöge anunciou uma prova formal de RH e da versão para L de Dirichlet; comunidades Lean e Mathlib certificaram a prova. O registro de Sutherland de 22/11, 04:35 UTC, documenta verificações e etapas ainda em andamento. Esta é atribuição a verificações externas; não compilamos nem auditamos a prova. O escopo formal listado não inclui L de Hecke ou automórficas em geral.

O [mapa inicial](ARQUITETURA_ALPOGE_20261122.md) acompanha a redução a uma cota unilateral de soma suavizada de primos em janelas, a desigualdade aritmética com theta/reticulados e a conclusão via equação funcional. Exposições humanas são parciais; foi registrado um ponto de notação de janelas a conferir. Simplicidade de zeros, momentos negativos, uniformidade de médias e ponte com física ou Collatz não decorrem automaticamente. Próxima tarefa: auditar a redução analítica e mapear hipóteses dos resultados existentes, preservando protocolos históricos.

**Continuação:** [redução analítica e matriz de hipóteses](ALPOGE_REDUCAO_MATRIZ_HIPOTESES_20261122.md). Conferidas a transformada de Mellin, o cancelamento em s=1 e o resíduo com multiplicidade; a arquitetura da prova por janelas e derivadas altas foi examinada, mas a cota de concentração e o código Lean não foram auditados independentemente. Mapeada a documentação até §II.24 da Cauda Projetada: o valor registrado já tem uma cadeia condicional, que ainda exige H-tab e outras entradas; isso não certifica o C2 completo. Próximo passo: demonstrar a concentração com constantes e conferir a seleção do polo, além de rastrear o enunciado Lean.

## Limite de custo e alvo por potencial — 25/10/2026

Derivações A sem nova enumeração: mu_{r+s}<=mu_r+mu_s; existe lambda=lim mu_r/r=inf mu_r/r, com a_*<=lambda<=3, onde a_* log a_*−(a_*−1)log(a_*−1)=log3 e8/5<a_*<5/3. A condição necessária binom(m,r)>=3^r prova que nenhum bloco de1–4 passos pode ter custo máximo<=2r; para5 passos essa obstrução de cardinalidade desaparece, sem provar viabilidade. Nota [limite de custo e potencial](../teorias/SYRACUSE_LIMITE_CUSTO_20261025.md).

Novo alvo formulado: potencial limitado V e ramos escolhidos com e+V(J_e(x))−V(x)<=2−eta. Um certificado com eta>0 daria custo médio abaixo de2; nenhum foi encontrado ou buscado nesta entrega. Se V é constante em classes mod3^h, a verificação exige as classes mod3^{h+1}, preservando o dígito necessário à inversão.

Wirsching preliminar, páginas4–5, relido com hash conferido: o critério de densidade requer minorante relativa à média na faixa central, não apenas presença em cada classe. Tradução exata entre Elka e o custo limitado, cobertura central, multiplicidades e novidade seguem abertas. Próximo trabalho: examinar potenciais simples e essa tradução antes de nova CPU; qualquer busca finita deve ter declaração e orçamento. Frente Riemann preservada.

## Cobertura uniforme fora da faixa central — 25/10/2026

Derivação A com certificado finito: todas as unidades módulo 3^n são atingidas, para n>=4 e custo total L(n)<=S<=2*3^{n-1}+n-1, onde L(n)=3n+4+((n-4) mod4). Em particular S>=3n+7 é suficiente dentro desse limite superior. A prova combina a base de54 classes, uma política de quatro ramos inversos de custo máximo12 e indução; melhora o limite preliminar4n. Nota [cobertura uniforme](../teorias/SYRACUSE_COBERTURA_UNIFORME_20261025.md).

Três testes passaram:240 políticas contra2.072 caminhos independentes,13.068 palavras construídas exatamente em todas as classes dos comprimentos4–8 e13.703 desigualdades de preenchimento. Exploração CPU0,038849s; verificação CPU2,218014s. Declaração e adendo preservam a seleção do bloco4 após exploração. Artefatos em `results/politica_inversa_20261025/`.

T008 continua `em execução`: a faixa central S=2n+O(sqrt(n)) permanece aberta. Não é convergência de órbitas positivas, ligação com RH ou novidade estabelecida. Próximo alvo: comparar com a literatura de ramos inversos e estudar analiticamente a razão entre pior custo e comprimento antes de ampliar enumerações. Revisão independente pendente.

## Complementaridade e redução dos custos — 20/10/2026

Recorrência vetorial implementada e conferida em8.598 pais da mesma grade25 perfis. No caso n8/S16, dos560 pais completos,457 usam uma parcela,102 precisam de duas e1 precisa de três. Uma regra universal com apenas duas parcelas falha nessa faixa. Os690 pais restantes têm algum filho ausente. Nota `teorias/SYRACUSE_COMPLEMENTARIDADE_20261020.md`.

Derivações A: e->e+2 leva o predecessor por b->4b+1 e reduz seu custo em2; o pai tem período3^{n-2}, e a rotação de filho que repete esse pai exige aumento exponencial em e, incompatível com custo central para n grande. Isso limita uma estratégia, não a complementaridade entre pais diferentes. Injeção adicional: aumentar apenas o último expoente dá monotonicidade das contagens mínimas sob rotação de resíduos quando S+delta<=C_n+n-1. Assim cobertura num custo inicial implica cobertura nos seguintes dessa faixa; o custo inicial ainda está aberto.

Dois testes passaram, CPU1,543s, sem nova faixa de comprimentos ou dados de zeros. Próximo alvo: correlação das ausências ao longo da órbita aritmética com custo decrescente, antes de nova CPU. Cobertura assintótica, novidade e revisão independente permanecem pendentes.

## Semente máxima e complementaridade de sufixos — 20/10/2026

Examinadas todas as11.664 palavras iniciais de4 expoentes. A parcela equilibrada máxima por custo/pai tem2.382 grupos(7.146 palavras). O transporte desse catálogo, ainda com sufixo fixo, não cobre todos os pais já completos: no caso n8/S16,560 pais têm os3 filhos,139 admitem grupo de prefixo4 e421 não. É um limite de todas as reescritas desse escopo, não só da família H.

A primeira diferença na grade(n5/S9/pai47) fornece uma identidade de5 expoentes: (1,1,3,1,3), (2,2,1,1,3), (1,2,3,2,1), custo9, offsets331/512,493/512,655/512. Ela altera também o sufixo e equilibra o último dígito; extensão analítica com custo extra0..159 e sufixos válidos. Disponibilidade por classe permanece aberta.

Nota `teorias/SYRACUSE_SEMENTE_COMPLETA_20261020.md`. Dois testes da semente e dois da identidade passaram, cerca de4,8s CPU somados. Próximo alvo é complementaridade entre parcelas de expoentes finais: pela recorrência positiva, um filho falta exatamente quando todas as parcelas lhe dão zero. Estudar essas interseções com os estados de custo, antes de ampliar catálogos ou comprimentos. Cobertura eventual, novidade e revisão independente continuam pendentes.

## Disponibilidade da família H — 20/10/2026

Recorrência exata por custo e resíduo escrita para os grupos de H. A identidade do último dígito continua válida, mas a disponibilidade em todas as classes falha no caso central ell8/S16:4.684 palavras atingem1.250 pais; H tem um grupo em apenas um pai(971 mod2187). O pai299 tem8 palavras e nenhum grupo de H. Isso não refuta disponibilidade eventual para ell grande nem cobertura por outras famílias. Nota `teorias/SYRACUSE_DISPONIBILIDADE_20261020.md`.

Dois testes exatos passaram,25 perfis mais2 bordas de semente, CPU0,574s. Nenhum dado real/reservado ou produção longa. Próximo alvo: comparar sementes completas e parcelas equilibradas por custo/resíduo, identificando se é necessário combinar famílias, emprestar custo ou aumentar o bloco. Não assumir minorante de H apenas porque sua massa global é positiva. T008 em execução; resultado negativo finito validado; Riemann preserva os alvos anteriores.

## Reescrita do último dígito — 19/10/2026

Construída uma família válida nas posições2–4: (1,1,9+d), (3,5,3+d), (2,8,1+d), com0<=d<=45. Ela preserva custo e módulo3^{ell-1} e preenche os três filhos módulo3^ell, com prefixo/sufixo fixos. A parcela H formada por esses grupos é exatamente equilibrada entre os filhos. O alvo ainda não demonstrado é positividade da massa de H dentro de cada classe grossa e custo; uma proporção global não basta. Nota `teorias/SYRACUSE_ULTIMO_DIGITO_20261019.md`.

Exploração declarada:48 perfis,82 fibras de três filhos; a identidade foi escolhida após consulta da grade. Dois testes exatos passaram,164 aplicações racionais, CPU da verificação0,521s mais0,014s da exploração. Sem nova faixa de dados, órbitas positivas, novidade estabelecida ou confirmação independente. A obstrução anterior para pares permanece válida; o bloco triplo que começa na posição1 também não pode preencher três filhos. Próximo alvo: contagem de H por custo e resíduo, antes de nova enumeração.

## Reescritas e correção de convenção — 19/10/2026

A ordem cronológica dos mapas Phi tem limites crescentes2,6,18,...; na ordem da árvore inversa são decrescentes. As duas notas novas de energia/cobertura confundiam essa identificação e foram corrigidas, com cópias anteriores preservadas. A cota geral de energia<=4/beta² permanece válida; os testes antigos não conferiam a identificação residual. Agora34 distribuições não vazias coincidem com os dois métodos existentes.

Mecanismo A: onde um par de expoentes admite transferir2 unidades de custo nos dois sentidos, as três versões preenchem os três filhos de uma classe. Com multiplicidade<=3, a fração de palavras com folga fornece uma minorante local. Essa fração ainda não foi controlada por classe. Obstrução A: uma única transferência adjacente não consegue mudar o último dígito preservando os anteriores. Dois testes exatos passaram, CPU3,996s, sem dados de zeros ou órbitas positivas. Nota `teorias/SYRACUSE_REESCRITAS_CUSTO_20261019.md`. Próximos alvos: massa com folga nas resoluções anteriores e reescritas coordenadas para o último dígito. Novidade e revisão independente pendentes.

## Alvo de cobertura formulado — 19/10/2026

A cota agregada será complementada por um alvo local, ainda não demonstrado: cada classe atingida módulo3^r deve enviar uma fração positiva de suas palavras para cada um dos três filhos módulo3^{r+1}, sob o mesmo custo e limites. A base das duas unidades módulo3 foi explicitada. Nota `teorias/SYRACUSE_COBERTURA_CRITERIO_20261019.md`. Variações apenas do prefixo com sufixo fixo não bastam: alcançam no máximo dois filhos. Próximo passo analítico: procurar reescritas de sufixos de mesmo custo, com controle das fibras. Sem cálculo novo; Riemann mantém os alvos já registrados.

## Concentração condicionada — 19/10/2026

Auditada a prova da majorante de Valbuena e a interpolação Lp (com mistura de Tao como entrada externa). A contagem por fibras permite uma consequência para o evento do projeto: para qualquer subconjunto E de palavras com custo total fixado e probabilidade beta>0, Energia(E)<=4/beta². A massa central beta>=b_C/sqrt(ell), já derivada anteriormente, dá energia O_C(ell), inclusive com os limites individuais. Não fornece minorante por resíduo nem conclusão sobre órbitas positivas. Novidade não estabelecida; sem revisão independente.

Nota: `teorias/SYRACUSE_ENERGIA_CONDICIONADA_20261019.md`. Dois testes exatos passaram:35 momentos e69 eventos não vazios, 0,417s CPU, sem dados reais/reservados. Próximo alvo de Collatz: explicitar a estimativa adicional necessária para cobertura, partindo desta cota agregada e da mistura condicionada já existente. Riemann mantém a prioridade da intensidade ponderada de pares; os termos inferiores e R3 seguem abertos. O registro de18/10 abaixo é histórico quanto à majorante e à extensão ao custo então pendentes.

## Execução das prioridades — 18/10/2026

T001: a contribuição de pares próximos no controle CUE(2) foi isolada por regiões e recupera o defeito conhecido de −1/2. Um lema condicional explicita a intensidade conjunta de gap/amplitude necessária para transferir o mecanismo; essa hipótese não foi provada para L. Nota: `teorias/EVENTOS_RAROS_CUE_20261018.md`.

T008: derivada a recorrência exata E_K−E_(K−1)=2·3^(K−1)H_K. Sob a densidade L¹/positividade já usadas, a sobreposição dos ramos dá f∉L² e crescimento pelo menos linear de E_K, sem constantes avaliadas. Antecedente direto da obstrução L² encontrado em fonte de Valbuena; demais resultados anunciados não auditados. Nota: `teorias/SYRACUSE_COLISOES_20261018.md`. Cinco testes novos passaram, 4,702s CPU, sem zeros reais ou reservados. R3 e termos inferiores de L seguem abertos. Próximos alvos: intensidade ponderada independente para pares; conferir a majorante bibliográfica antes de adaptar energia ao custo condicionado.

## Atualização prioritária — 14/10/2026

A frente principal é a derivação por razões dos momentos negativos (Conjecturas7/8 dePearce-Crump), seguida de termos inferiores. A antiga conclusão analítica daEtapaB foi retirada por falta de uniformidade nos deslocamentos; tabelas numéricas preservadas. Plano: `hipoteses/PLANO_RAZOES_MOMENTOS_NEGATIVOS.md`; errata: `hipoteses/ERRATA_ETAPA_B_20261013.md`.

**R3 em execução:** geradores aritméticos fechados e duas constantes principais recuperadas formalmente. A tentativa de estimar o erro identificou que seu perfil polar contém o próprio desvio do momento. Não foi obtida cota sublinear. Há uma representação exata fora da diagonal na região de convergência absoluta; o alvo atual é justificá-la por truncamento/continuação com erro controlado na faixa crítica. Nota: `hipoteses/RAZOES_ERRO_PERFIL_POLAR_20261014.md`. Termos inferiores emT continuam abertos.

O controleCUE mostra que a primeira correção pode não comutar com a média: `hipoteses/RAZOES_DISCRETAS_MOMENTOS_NEGATIVOS_20261013.md`.Última verificação:8 testes pertinentes passaram, sem consultar zeros reais ou dadosMN/H-004 reservados. Os26 testes da entrega anterior não foram repetidos nesta. Collatz permanece complementar. Histórico abaixo deve ser lido com esta atualização.

**Exploração complementar — 15/10:** `teorias/DIRECOES_20261015.md` organiza cinco apostas, com dez fichas no registro. Novas frentes: concentração/colisões de Syracuse, Hilbert/memória/primeira passagem e comparação modular. Busca dirigida com quatro fontes primárias arquivadas; novidade não estabelecida. Derivações elementares delimitam perda de transientes pelo determinante e a ausência de uma conjugação projetiva simples com Gauss; controle CUE(2) explicita média finita/variância infinita. Não transferem resultados a RH/Collatz. Sem simulação ou dados de zeros nesta entrega; R3 permanece como acima.

## 1. O que é o projeto

Espectroscopia inversa dos zeros da função zeta: medir, com protocolos pré-registrados e controles, que informação
aritmética e dinâmica é recuperável de listas finitas de zeros, e avaliar classes de operadores candidatos (programa de
Hilbert–Pólya). **O projeto não tenta provar RH e não afirma nada a favor dela.**

## 2. Regras de trabalho (obrigatórias)

- **Declaração prévia antes de cálculo que decide algo**, com SHA-256 em `.sha256` ao lado. Protocolos não mudam
  depois de ver dados; mudanças só por adendo com causa.
- **Custo de CPU** (`results/registro_hipoteses/ADENDO_REGISTRO_v2_2.md`, `0b505348…`, e erratas): execução **longa**
  (> 4 h-CPU acumuladas) só com previsão discriminante, viabilidade demonstrada e teto declarado (`RLIMIT_CPU`, não
  `timeout`). Antes de gastar CPU, perguntar: **o resultado pode surpreender?** Se a teoria já determina a resposta,
  não é experimento.
- **Resultados negativos e falhas são registrados**, nunca apagados.
- **Rótulos:** A (matemática conhecida, com hipóteses), B (reprodução numérica), C (achado com novidade a investigar),
  D (conjectura). Separar sempre o condicional (RH, H-tab, conjecturas) do incondicional.
- **Sem afirmação de novidade** sem busca bibliográfica adequada.
- **Fontes:** só vale o que foi lido na fonte, com página. Cada fonte vai para `archive/fontes_etapa11/` e é registrada
  em `archive/fontes_etapa11/MANIFESTO.csv` (URL, versão, data, páginas, SHA-256). PDFs/HTML/TeX de terceiros **não**
  entram no git. Notas de leitura em `hipoteses/leituras/`.
- **Código e artefatos congelados** (m3/m4, certificado, fichas com `.sha256`) não são editados; código novo vai em
  módulo novo.
- **Um agente por vez no repositório.** Sessões paralelas já editaram os mesmos documentos; evitar.
- **Formato:** `* -text` (`.gitattributes`); vários CSVs usam **CRLF** (por exemplo `archive/fontes_etapa11/MANIFESTO.csv`).
  Preservar os bytes de fim de linha.
- **Documentação em português.** Commits em branch, nunca direto na `main`; o usuário integra e faz o push.
- Instruções adicionais de agente: `AGENTS.md` local (fora do repositório público).

## 3. Onde cada coisa está

| Assunto | Documento |
|---|---|
| Plano geral (etapas 0–13, marcos M1–M5) | [../PLANO_IMPLEMENTACAO.md](../PLANO_IMPLEMENTACAO.md) |
| Log detalhado | [ANDAMENTO.md](ANDAMENTO.md) |
| Protocolos m3/m4 e resultados M1–M4 | [PROTOCOLO.md](PROTOCOLO.md), [RELATORIO_CONSOLIDADO.md](RELATORIO_CONSOLIDADO.md) |
| Etapa 11 (matriz de operadores, certificado, controles) | [ETAPA11_PLANO.md](ETAPA11_PLANO.md), [ETAPA11_MATRIZ_OPERADORES.md](ETAPA11_MATRIZ_OPERADORES.md), `results/etapa11_r5/`, `results/etapa11_6_controles/` |
| Registro de hipóteses (H-*) | [REGISTRO_HIPOTESES.md](REGISTRO_HIPOTESES.md), `results/registro_hipoteses/` |
| Caderno de hipóteses, planos, bibliografia (B1–B22) | `../hipoteses/` ([README](../hipoteses/README.md), [BIBLIOGRAFIA](../hipoteses/BIBLIOGRAFIA.md)) |
| Variância numérica e órbitas curtas (VN-1) | [../hipoteses/FICHA_VARIANCIA_NUMERICA.md](../hipoteses/FICHA_VARIANCIA_NUMERICA.md), `results/variancia_numerica_20260926/` |
| Collatz | [PLANO_COLLATZ.md](PLANO_COLLATZ.md), `results/collatz_cl0/`, `../hipoteses/PLANO_PONTE_DIRETA_COLLATZ_RIEMANN.md` |

## 4. Resultados centrais (não refazer)

| Resultado | Rótulo | Onde |
|---|---|---|
| **C1/C2:** linhas em log p recuperadas sem catálogo; coeficientes concordam (máx. entre elegíveis ≤ 2,6·10⁻⁹) nos 30 blocos (zeros 10.001–100.000) | B | RELATORIO_CONSOLIDADO |
| **C3:** CDF de espaçamentos e K_c rejeitam Poisson e o GUE finito de 3.000 níveis em todos os blocos; Var(s) abaixo do GUE. Restrição ao procedimento de comparação, **não** refutação da universalidade assintótica. K_c tem um pico em τ = 1 ainda sem explicação quantitativa (D) | B | RELATORIO_CONSOLIDADO §3.3 |
| **Certificado 11.3b:** fidelidade numérica (N) incondicional; ligação (T) \|r̂ − 1\| ≤ 10⁻⁶ sob RH e H-tab, 461 linhas elegíveis. Publicado no Zenodo (doi:10.5281/zenodo.22811040). **Sem auditoria independente** | B | ETAPA11_3B_* |
| **Matriz de operadores:** K1, K5a, K5b, K7, K8, K9 incompatíveis (demonstrado/derivado no escopo registrado); K3a e K4 condicionais; K12 é controle de ajuste | A/B | ETAPA11_MATRIZ_OPERADORES |
| **Zeros de Dirichlet** (12.000 por caractere): execuções originais **reprovadas** em V1/V2 (preservadas); corrigidas pelo passe D3. χ₋₄ **validado** (D3 + V2′, 26/09); χ₅ validado no D3, **V2′ não executada** | B | `results/etapa11_6_controles/dirichlet/completude/` |
| **Controle Maass `ctrl-maass-v1`:** não passa pelos critérios declarados (nulo superestima o ruído ~10⁵); observação exploratória de coeficientes com razão 1 ± 10⁻⁶–10⁻⁴ | B/C | RELATORIO_MAASS_v1 |
| **VN-1 (26/09):** Σ²(L) dos zeros de ζ segue a fórmula semiclássica de Berry (só primos) e não o GUE, em 9/9 blocos, inclusive nas ressurgências previstas; em L(s, χ₋₄), a curva com a órbita log 2 removida vence a alternativa (Δχ² = 164); χ₅ inconclusivo. Extensão a χ confirmada em Bogomolny–Keating 2013; **sem novidade** | B | `results/variancia_numerica_20260926/RESULTADO.md` e adendo 1 |
| **EXP26-2, viabilidade (26/09):** em GUE sintético, o resumo espectral não autorizou avançar em nenhuma severidade (k = 6, 30: parar; k = 2, 12: inconclusivo) | B | `results/exp26_2_viabilidade_20260926/RELATORIO.md` |
| **Leituras Collatz–Riemann:** Meinardus 2001, Siegel (Parte I.5), Bell–Lagarias 2015 e bibliografias de Lagarias: **nenhuma ligação com os zeros de ζ**; ζ só aparece como série da sequência constante. Siegel (2.25)/(2.26) têm erro, corrigido e verificado numericamente | A/B | `hipoteses/leituras/B18`–`B20` |

| **MN-1 (27/09): Conjectura 7 de Pearce-Crump** (Σ 1/\|L′(ρ,χ)\|² ∼ (A_q/2π)T, arXiv jun/2026): teste diferencial χ/ζ favorece o fator aritmético em χ₋₄ (R = 0,655 [0,592; 0,715], previsto 2/3) e χ₅ (0,827 [0,753; 0,901], previsto 5/6), excluindo as alternativas | **C** (novidade a investigar) | `results/momentos_negativos_20260927/RESULTADO.md` |
| **MN-2 (27/09): Conjectura 8 de Pearce-Crump** (Σ \|L(2ρ,χ²)/L′(ρ,χ)\|² ∼ (φ(q)/q)T/2π): χ₋₄ R₈ = 0,490 [0,430; 0,549], previsto 1/2, excluindo 1 e 2/3; χ₅ 0,753, previsto 4/5 | **C** | `results/momentos_negativos_20260927/RESULTADO_C8.md` |
| **MN-3 (28/09): χ₈ e χ₁₂** — χ₁₂: Conj. 7 R = 0,501 [0,445; 0,555] (1/2), Conj. 8 R = 0,340 [0,301; 0,381] (1/3); χ₈: 0,687 (2/3) e 0,558 (1/2). **Total: 4 caracteres, 8 testes, 8 favoráveis** | **C** | `results/momentos_negativos_20260927/RESULTADO_MN3.md` |

**Balanço honesto:** os primeiros candidatos a resultado C são a MN-1 e a MN-2, ainda sem busca bibliográfica adequada. O resto é
infraestrutura rigorosa e reprodução numérica de teoria conhecida (B).

## 5. Estado das frentes

| Frente | Estado |
|---|---|
| Etapas 0–10 (M1–M4) | validadas |
| 11.1–11.4 | matriz madura (1 pendência: K7 M4); 11.3b encerrada com itens abertos; 11.4 documental |
| 11.5 | não iniciada |
| 11.6 controles | Dirichlet: dados validados (exceto V2′ de χ₅); Maass: não passa; estádio: **encerrado por prioridade** (diagnóstico de poder abortou em g04, parcial e `inconclusivo`) |
| **H-004** (previsão do erro do estimador em L(s, χ)) | **adiada por prioridade** (`results/registro_hipoteses/H-004/ADENDO_H004_3.md`): exigiria a V2′ de χ₅ (~40–50 h-CPU), e o desfecho é quase determinado pela fórmula explícita. Reserva e02–e04/f02–f04 mantida |
| **VN-1** | concluída (ver §4) |
| **Pico de K_c em τ = 1 (PT-1)** | executado em 27/09: primário **inconclusivo**, agregado incompatível. Pico real (não GUE); altura superestimada ~2,3× pelo modelo gaussiano; correção de 1/6 confirmada diretamente; **falha localizada na gaussianidade** (`results/pico_tau1_20260926/RESULTADO.md`) |
| EXP26-1, EXP26-3 a 5 (`hipoteses/DIRECAO_EXPERIMENTAL_20260926.md`) | propostas; não iniciadas |
| Collatz | CL0 entregue (documental); CL1 não executada; ponte direta sem mecanismo encontrado; A₅(x) (ramos 5/16) como pergunta barata, não iniciada |
| Etapas 12–13 | pendentes |

## 6. Próxima tarefa recomendada

1. **PT-1 concluída** (ver §5). Aberto (D): a função característica dos k-desvios em 2π, que controla a altura do pico.
2. **Norte científico: momentos negativos discretos (MN-1).** Busca bibliográfica adequada de testes numéricos
   anteriores; extensão a mais caracteres (condutores compostos e caracteres complexos) e à Conjectura 8.
3. **Relatório consolidado reprodutível** (C1–C3, VN-1, pico τ = 1, Dirichlet), como produto final citável.
4. Manter as demais frentes congeladas até o relatório existir.

## 7. Outras pendências

- Reclassificar K7 M4 como L (aguarda o usuário).
- Auditoria independente do certificado; procedência/licença completas de `zeros1`.
- `archive/fontes_etapa11/Lagarias&Weiss.tex`: transcrição de origem não registrada, **não é fonte**; fica fora do git.
- `docs/PLANO_COLLATZ.md` e `docs/RELATORIO_CONSOLIDADO.md` ainda mencionam `AGENTS.md`/`prompt.txt`, ausentes do
  repositório público.

## 8. Ambiente e git

- Python: `.venv/bin/python3`; testes: `.venv/bin/python -m pytest -q tests` (**53 passam**, ~50 s, em 27/09).
- Trabalho em curso no branch `revisao-poder-e-hipoteses`. `main` em `e78f96a` (19/09/2026).
- Fora do git por decisão: `paper/`, `hyperref/`, `archive/fontes_etapa11/odlyzko_zeros6_primeiros_2001052.txt`
  (36 MB), PDFs/HTML/TeX de fontes, estados de execução retomável (`progresso_*.json`).

## Atualização documental — 08/10/2026

Família 003 de openai/math: [auditoria dirigida e errata](../results/auditoria_openai_math_20261007/REVISAO_20261008.md). Identidade algébrica local conferida; verificação Lean bloqueada na pré-verificação e prova global não auditada integralmente. A hipótese de região sem zeros 7/8 não substitui RH na nossa cota uniforme. As prioridades e conclusões científicas anteriores permanecem.

### 11/10/2026 — auditoria localizada de QRH

Conferida a aplicação da densidade de zeros à equação (16) do manuscrito de Kintali: sem incompatibilidade encontrada, tomando o Lema 3.3 externo como entrada. Isso não valida a demonstração global. Nota: [auditoria de densidade](../hipoteses/leituras/QRH_AUDITORIA_DENSIDADE_20261011.md). Próximo ponto sugerido: Lema 3/Apêndice B; não executado nesta auditoria. Nenhum dado reservado consultado.

### 12/10/2026 — alvo matemático dos filtros de Collatz

Fechamento derivado em família infinita de congruências, com período mínimo 3^m para a contagem completa de ancestrais. Normas controladas para R=L+/2, mas a normalização natural de média um exige trabalho adicional. [Nota matemática](../hipoteses/COLLATZ_FILTROS_FECHAMENTO_20261012.md). Controles exatos pequenos passaram (5,52 s-CPU); CL1 e campanhas extensas não executadas. Nenhuma ligação com zeros de funções L demonstrada.

### 12/10/2026 — memória finita de médias das árvores

[Nota](../hipoteses/COLLATZ_MEMORIA_FINITA_20261012.md): fechamento exato das médias módulo 3^K na normalização natural, contração Hölder e erro fraco uniforme demonstrados. Controle forte das densidades continua inconclusivo e foi reduzido a convergência uniforme a uma densidade contínua. Relação com antecedentes de Applegate–Lagarias conferida, sem novidade reivindicada. Próxima revisão: resultados posteriores de regularidade; não ampliar campanhas. Piloto racional completo em 0,297 s-CPU, nenhum dado reservado.

### 12/10/2026 — fontes organizadas e lacuna aritmética localizada

[Síntese da leitura](../hipoteses/COLLATZ_REVISAO_REGULARIDADE_20261012.md): Wirsching preliminar lido; Tavares e Hateley v1 lidos de forma dirigida. O primeiro explicita a lacuna por resíduos; Tavares afirma resolver dois elos, sem resolver (⋆3), e apresenta identidade Mellin com ζ conferida localmente. A identidade vale para outras bases, portanto ainda falta especificidade aritmética. Hateley v1 tem inconsistências demonstradas e não fornece fechamento. PDFs organizados com hashes, nenhuma execução científica nova. Próximo trabalho permanece analítico: custo e resíduos conjuntos, não aumento de profundidade.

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
