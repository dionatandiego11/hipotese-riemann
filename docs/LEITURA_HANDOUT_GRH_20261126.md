# Handout riemann-rev: leitura inicial dirigida

Fonte: [handout.pdf](https://nasqret.github.io/riemann-rev/writeup/handout.pdf), cópia `archive/leituras/nasqret_20261126/handout.pdf`, SHA-256 `8e68d462face243f5eddae28774a2d3ff52db1b4ff545b771d3307f0460f5f2d`, PDF produzido em 26/11/2026. Ele examina `lsernau/grh-lean`, edição compacta, revisão `72fead1`.

**Escopo:** o PDF tem 1.353 páginas. Foram lidos a apresentação, o resumo, a descrição da metodologia e limites, a síntese da arquitetura, a discussão sobre resultados citados e o trecho do capítulo II relativo à caixa livre de zeros. O restante não foi lido integralmente; não houve auditoria independente das provas, execução Lean ou conferência da fonte primária de Jutila nesta rodada.

O handout informa que leitores, autor e revisores do texto foram sistemas de IA. O programa de verificação compara as citações e argumentos com o fonte Lean, mas não garante que a interpretação matemática esteja correta. O próprio documento relata que sua compilação independente estava em andamento e que não houve leitura humana integral; o histórico da compilação é apenas o estado registrado na versão consultada. Os autores dizem não estar afirmando que RH está demonstrada.

## Estrutura descrita

O documento percorre 24 unidades e organiza a exposição em oito capítulos. O encadeamento apresentado é: formas curtas (A), formas suficientes (B) e formas integrais longas (C); comparação de covolumes; desigualdade principal; cota unilateral para uma soma de primos; critério de não anulação; e dedução para ζ e funções L de Dirichlet. A parte de biblioteca de apoio é citada, não lida integralmente na exposição. O documento fornece um catálogo e aponta que a relação entre algumas afirmações e fontes publicadas não foi identificada.

## Ponto especialmente relevante para a auditoria do projeto

Na p. 16 do próprio documento e no capítulo II, Input 5, a exposição distingue a afirmação sobre zeros de torções quadráticas para um caráter fixo **real ou não real** da referência de Jutila citada pelo código, apresentada como tratando caracteres reais. Para caracteres não reais, o handout diz não ter encontrado uma fonte publicada para a forma necessária. Também relata que a biblioteca formal prova a variante, com um argumento que passa a caracteres primitivos, usa três retas e uma média quadrática suavizada; esse relato não foi verificado por nós.

A distinção é essencial: uma referência não localizada para a variante não demonstra que a variante formal seja falsa, e a mera existência de código formal também não prova que sua interpretação bibliográfica já foi validada por nós. A auditoria anterior deve ser atualizada apenas depois de cotejar o enunciado formal, as hipóteses da fonte original e a cadeia usada, com revisões fixadas. O handout também lista outros insumos sem contraparte publicada identificada no formato usado; não os classificamos como erros.

Não há no trecho lido construção de um Hamiltoniano de Riemann nem ponte com Collatz. Sua utilidade imediata para o projeto é orientar uma leitura verificável da estimativa de densidade, não justificar uma transferência automática de resultados.
