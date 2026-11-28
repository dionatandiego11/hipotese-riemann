# Loop de Estudo e Verificação — Iteração 4: Das Contagens Discretas Finitas à Modulação pela Função Zeta de Riemann

28/11/2026. Quarta iteração do loop autônomo de estudo e verificação científica.

## 1. Contexto e Objetivo
Na Iteração 3, verificamos a identidade de inversão de Mellin para o produto infinito assintótico $P(s) = \sum_{i=0}^\infty \log(1 - e^{-2 \cdot 3^i s})$. O objetivo desta quarta iteração é realizar o cruzamento completo com a **aritmética combinatória discreta e finita** dos ramos de predecessores de Collatz (`cost_counts` e `generator_counts` de `collatz/cost_residues.py`), respondendo a duas questões:
1. Em que escala finita (nível $L$ da árvore inversa) as contagens inteiras exatas $N_L(k)$ passam a exibir a assinatura log-periódica de período $\log 3$ governada por $\zeta(1 - 2\pi i / \log 3)$?
2. Como as classes de resíduos módulo $3^R$ se comportam sob a mesma transformada de Laplace discreta?

Classificações conforme `AGENTS.md`: **[A]** derivações exatas; **[B]** verificações numéricas controladas; **[C]** achados experimentais; **[D]** conjecturas.

---

## 2. Ponte Combinatória Discreta → Contínua [A]

### 2.1 Polinômio Gerador de Custos Inteiros Finitos
Para um nível finito $L \ge 1$, o número exato de caminhos de predecessores de custo total $k \in \{0, \ldots, K_{\max}(L)\}$ (com $K_{\max}(L) = 3^L - 1 - L$) é o inteiro $N_L(k)$ dado pelos coeficientes de:
$$Q_L(t) = \sum_{k=0}^{K_{\max}(L)} N_L(k) \, t^k = \prod_{i=1}^L \frac{1 - t^{2 \cdot 3^{i-1}}}{1 - t}$$
Substituindo $t = e^{-s}$ ($s > 0$) e isolando o numerador de dilatação de escala 3, recuperamos o produto finito diretamente a partir dos inteiros $N_L(k)$:
$$P_L(s) := \sum_{i=0}^{L-1} \log\left( 1 - e^{-2 \cdot 3^i s} \right) = \log\left( \sum_{k=0}^{K_{\max}(L)} N_L(k) e^{-k s} \right) + L \log(1 - e^{-s})$$

### 2.2 Polos em $s$ Pequeno e Anulação por Zero Trivial de $\zeta$ [A]
Para comparar $P_L(s)$ com a série de Fourier da função zeta em valores moderados de $s$ (como $s \sim 10^{-3}$), é necessário incluir os polos negativos de Mellin em $w = -1, -2, -3, -4$:
- Em $w = -1$: $\mathrm{Res} = +\frac{s}{2}$.
- Em $w = -2$: $\mathrm{Res} = -\frac{s^2}{48}$.
- **Em $w = -3$:** O termo envolve $\zeta(1 + w) = \zeta(-2) = 0$ (zero trivial da função zeta de Riemann), anulando identicamente o termo cúbico $s^3$.
- Em $w = -4$: $\mathrm{Res} = +\frac{s^4}{14400}$.

Portanto, o fundo suave exato até $\mathcal{O}(s^6)$ é:
$$P_{\text{suave}}(s) = P_0(s) + \frac{s}{2} - \frac{s^2}{48} + \frac{s^4}{14400}$$
A diferença entre o produto finito $P_L(s)$ e o infinito $P(s)$ decai duplamente exponencialmente assim que $2 \cdot 3^L s > 1$:
$$|P(s) - P_L(s)| \sim e^{-2 \cdot 3^L s}$$

### 2.3 Assimetria de Resíduos Módulo $3^R$ [A]
Nos contadores modulares `generator_counts(L, K_max)`:
1. Todo múltiplo de $3$ ($r \equiv 0 \pmod 3$) possui contagem identicamente nula, pois o levantamento afim $(3b+1)2^{-j-1}$ nunca produz múltiplos de 3.
2. Para $R = 1$ (classes unidades $1, 2 \pmod 3$), a alternância de sinal $2^{-j-1} \equiv (-1)^{j+1} \pmod 3$ implica que a assimetria relativa ponderada por $e^{-ks}$ é dada exatamente por:
   $$\frac{W_L(2; s) - W_L(1; s)}{W_L(2; s) + W_L(1; s)} = \pm \tanh\left(\frac{s}{2}\right)$$
   desaparecendo linearmente como $s/2$ quando $s \to 0$.

---

## 3. Protocolo Experimental e Resultados [B]

1. **Transição Combinatória ($L = 4 \ldots 10$, $s_0 = 0.002$):**
   Calculando $P_L(s)$ estritamente a partir dos inteiros $N_L(k)$ gerados por `cost_counts(L, K_max)` em uma malha de 32 pontos ao longo de $[s_0, 3s_0]$, observa-se a transição brusca regida pelo parâmetro adimensional $\Lambda_L = 2 \cdot 3^L s_0$:
   - Para $L \le 6$ ($\Lambda_L < 3$), o corte finito domina e mascara a oscilação.
   - Em $L = 7$ ($\Lambda_7 \approx 8.75$), o sinal emerge com erro relativo de $\sim 15\%$.
   - Em $L = 8$ ($\Lambda_8 \approx 26.24$), o erro cai 8 ordens de grandeza para $\sim 1.8 \times 10^{-9}$.
   - Em $L = 9$ ($\Lambda_9 \approx 78.73$) e $L = 10$ ($\Lambda_{10} \approx 236.2$, avaliado a 30 dígitos `mpmath`), o coeficiente extraído das contagens inteiras coincide com $c_{1, \text{theo}}$ de $\zeta(1 - 2\pi i / \log 3)$ com erro relativo de até **$6.21 \times 10^{-12}$** (11 dígitos significativos).

2. **Controle de Resíduos ($L = 5$, $R \in \{1, 2, 3\}$):**
   Verificada a ausência exata de múltiplos de 3 e a concordância da assimetria módulo 3 com $\tanh(s/2)$ a precisão de ponto flutuante ($\sim 10^{-15}$).
