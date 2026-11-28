# Nota recebida: horizonte p-ádico e sobrevivência de órbitas

Data do recebimento: 27/11/2026. **Fonte:** transcrição fornecida pelo usuário nesta conversa, com títulos “The missing theorem: integers are generic beyond their own digits” e “Following the size lead”. Autoria, URL, versão original, licença, definições anteriores (`round 3`, `schema/window.md`) e arquivos `survive.c`, `analyse.py`, `stopping.py`, `check_log.py` e saídas mencionadas não foram fornecidos nem verificados. Esta entrada é um **registro de comunicação**, não uma publicação bibliográfica confirmada. Não arquivamos os códigos ou dados; números abaixo são atribuídos à transcrição, sem reprodução independente.

## Ideia e conjectura recebidas

Para uma classe de mapas aritméticos por ramos, a nota propõe comparar contagens de inteiros positivos que permanecem sem descer com medidas Haar p-ádicas de padrões sobreviventes. Afirma que o controle por classes de resíduos é direto até uma profundidade da ordem de `log_p X`, chamada horizonte, e conjectura uma lei além desse horizonte. Para `N(X,b)` e `P(b)` definidos no texto recebido:

\[
|N(X,b)-XP(b)|\le \varepsilon(X)XP(b)+X^{\varepsilon(X)},\quad
\varepsilon(X)\to0,\quad b\le K\log_p X,
\]

para cada K fixo. A nota atribui a `P(b)` uma taxa `p^{-(1-h)b+o(b)}` e propõe `C*=1/(1-h)` como escala heurística. Não verificamos a existência do expoente, a dimensão `h`, suas hipóteses ou a uniformidade da estimativa. O texto também sugere uma generalização a inícios racionais e estima que sistemas aparentados teriam a mesma lei; isso permanece conjectural e requer definições precisas para sinais, denominadores, ciclos e medida.

A tabela transcrita informa comparações em diferentes faixas para `3x+1`, `split5_3`, `K7`, `3x-1` e `3x+5`, incluindo números perto de 1 para algumas razões observado/esperado. Não há validação independente da construção de `P(b)`, das amostras, dos erros, dos valores de `h` nem da dependência entre células; os valores de qui-quadrado por célula não são interpretados aqui como testes calibrados. O registro não reivindica descoberta nova nem independência dos dados.

## Auditoria lógica inicial

1. **E não implica GLOBAL pela dedução apresentada.** Se `C>1/(1-h)` e a assíntota de `P` vale na escala usada, `XP(C log_p X)` tende a zero, mas o erro permitido `X^ε(X)` pode ser maior que 1 e até crescer. A cota, por si, não força a contagem inteira a ser zero. Por exemplo, `ε(X)=1/sqrt(log X)` satisfaz `ε→0`, mas `X^ε→∞`. Um erro absoluto `o(1)` na escala pertinente seria suficiente para excluir sobreviventes, desde que o objeto contado corresponda à queda real. Não afirmamos que seja necessário.
2. **Sharpness requer prova própria.** Quando o termo principal cresce como potência positiva, o erro subpolinomial pode tornar-se desprezível; ainda se deve demonstrar que os sobreviventes obtidos são infinitamente muitos inteiros distintos e acertar os quantificadores.
3. **Ramos e queda real são objetos distintos.** Para `T(n)=n/2` se par, `T(n)=3n+1` se ímpar, os inícios 1 e 5 são congruentes módulo 4 e seguem o padrão ímpar–par–par: `1→4→2→1` e `5→16→8→4`. O segundo cai abaixo de seu início e o primeiro não. A dependência da sequência de ramos de resíduos não implica, sem mais hipóteses, que a queda real seja uma propriedade dessa classe. O termo afim aditivo deve ser preservado.
4. **Distância a Ω:** a identidade alegada exige definições compatíveis de sobrevivência, métrica, número de passos/divisões e Ω, e a propriedade de extensão de cilindros finitos a caminhos infinitos. Nenhuma dessas condições foi conferida na fonte primária.
5. **W4 e métodos diofantinos:** W4 depende de W2, do mapa e das convenções não recebidas; os enunciados e alegações atribuídos a Yu, ao Teorema do Subespaço e a abc não foram cotejados com fontes. Não se afirma que esses métodos sejam incapazes de resolver o problema.

## Relação com nosso projeto e próxima tarefa

A pergunta sobre composições de ramos e propagação de informação aritmética é próxima de [COLLATZ_MEMORIA_FINITA_20261012](../COLLATZ_MEMORIA_FINITA_20261012.md), mas aquele trabalho usa uma medida de Haar em `Z_3` para árvores inversas normalizadas; não identifica essa medida com a distribuição de sobrevivência de trajetórias positivas em `Z_p` da nota recebida.

Próxima etapa documental: obter as fontes e definições, distinguir `σ_real` e `σ_inclinação`, escrever a fórmula afim com seu domínio e provar exatamente a qual evento cada cilindro corresponde. Só depois formular uma conjectura nova ou comparar dados. Não há protocolo congelado, experimento ou conclusão C nesta entrada.
