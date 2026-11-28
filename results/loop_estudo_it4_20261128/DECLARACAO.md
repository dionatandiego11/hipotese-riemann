# Declaração — Loop de Estudo e Verificação (Iteração 4), 28/11/2026

Desenvolvimento determinístico. Pré-registro anterior à execução da rodada.

1. **Transição Combinatória Discreta ($L = 4 \ldots 10$):**
   A partir das contagens inteiras exatas `cost_counts(L, K_max)` de `collatz/cost_residues.py`, calcular a transformada de log-Laplace discreta $P_L(s) = \log(\sum_k N_L(k)e^{-ks}) + L\log(1 - e^{-s})$ em 32 pontos ao longo de um período $\log 3$ a partir de $s_0 = 0.002$.
   Remover o fundo suave exato $P_{\text{suave}}(s) = P_0(s) + s/2 - s^2/48 + s^4/14400$ e extrair o coeficiente fundamental de Fourier $c_{1, L}$ para cada $L \in \{4..10\}$.
   Verificar a transição regida por $\Lambda_L = 2 \cdot 3^L s_0$: erro relativo elevado para $L \le 6$ e convergência abaixo de $10^{-8}$ para $L \ge 8$.

2. **Análise de Classes de Resíduos Módulo $3^R$ ($L = 5$, $R = 1, 2, 3$):**
   Usar `generator_counts(5, 237)` para computar os pesos totais ponderados por $e^{-ks}$ em $s \in \{0.1, 0.02, 0.005\}$.
   Verificar que resíduos múltiplos de $3$ têm contagem identicamente nula, que a assimetria das unidades mod 3 coincide exatamente com $\tanh(s/2)$ (tolerância $< 10^{-12}$), e registrar os desvios máximos entre as unidades módulo 9 e módulo 27.

Teto de 30s CPU. Nenhuma aleatoriedade. Sem dados de zeros reais.
