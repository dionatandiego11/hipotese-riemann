# R001 — formulação e crítica em paralelo

28/11/2026. Dois subagentes desta sessão receberam tarefas somente leitura. Não houve execução no Prime Studio nem chamadas a modelos externos; não foi medida gratuidade dos subagentes desta sessão. Propostas D, sem novidade estabelecida ou experimento.

## Alvos formulados pelo revisor de minorantes

Fontes lidas pelo subagente: `teorias/SYRACUSE_COBERTURA_CRITERIO_20261019.md` e `teorias/SYRACUSE_LIMITE_CUSTO_20261025.md`.

1. Procurar, após tradução exata para Elka, uma constante positiva uniforme que limite a menor contagem pela média na faixa central declarada. Cobertura por uma palavra em cada classe é insuficiente quando a média cresce.
2. Procurar transformações de preenchimento com fatores de retenção cuja perda logarítmica acumulada seja uniformemente limitada, além de uma minorante inicial módulo 3. Positividade de cada fator isolado não basta; um fator fixo inferior a 1 pode produzir perda exponencial.

Esses são alvos, não mecanismos construídos. Energia média e proximidade L1 não excluem por si só classes vazias. O potencial de custo seleciona caminhos e não fornece automaticamente uma contagem de caminhos por destino.

## Estado da integração externa

Instalação localizada em `/home/dionatandiego11/Downloads/prime-agent-studio-openrouter`; README consultado. Missão em `biblioteca/loop/equipe/MISSAO_PRIME.md`. Não houve leitura de chaves, mudança de configuração nem execução de tarefa no Studio. A missão limita a primeira rodada e exige revisar antes de escalar.

## Alvos do revisor de potenciais — ainda sujeitos à auditoria do argumento

O subagente propôs fechar o espaço finito por um operador robusto: para cada classe a módulo 3^h, tomar o máximo sobre seus três levantamentos b módulo 3^{h+1} do mínimo admissível de e+V(J_e(b) mod 3^h), com 1≤e≤E. Essa ordem max/min preserva a escolha do ramo com informação fina; a troca min/max não é justificada. A equivalência com o certificado de potencial foi proposta como lema elementar, mas ainda não recebeu demonstração e revisão independente neste registro. Não está promovida a A.

Como teste futuro, sugeriu h=2, E=6 e potencial racional normalizado por V(1)=0, verificado nas 18 classes unitárias módulo 27. Essa escolha é proposta D sem evidência favorável; não constitui declaração congelada de execução. Uma inviabilidade só eliminaria essa família. Prioridade: escrever e auditar o lema antes de buscar o potencial.
