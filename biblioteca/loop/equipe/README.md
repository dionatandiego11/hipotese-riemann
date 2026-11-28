# Equipe de pesquisa assistida

28/11/2026. Integração preparada para a instalação local `prime-agent-studio-openrouter`. A documentação local do Studio descreve equipes manual/automática com Analysis e Reviewer e catálogo de modelos gratuitos. Essas capacidades foram conferidas no README, não testadas ponta a ponta nesta entrega.

## Primeiro uso

1. Abrir o Prime Agent Studio existente, sem criar um segundo servidor.
2. Selecionar a pasta deste projeto e equipe manual.
3. Conferir no catálogo preço zero e modelos habilitados por papel; desabilitar fallback pago. Conferir permissões somente leitura de Supervisor e especialistas.
4. Usar a missão em [MISSAO_PRIME.md](MISSAO_PRIME.md). Começar com dois especialistas e uma rodada, depois revisar a exportação.
5. Incorporar resultados revisados em `biblioteca/loop/rodadas/` com autoria/modelo e limitações; atualizar a fila. Só então iniciar a próxima rodada.

Modelos gratuitos têm cotas e disponibilidade variável; vários agentes não multiplicam a cota da conta. Fonte oficial consultada: https://openrouter.ai/collections/free-models/ . Nenhuma conta foi acessada e nenhuma chave foi lida ou copiada. A configuração e o envio de uma tarefa ao Studio permanecem pendentes de execução; não há loop externo ativo por esta integração.

## Papéis ao longo do ciclo

Bibliotecário (fontes), tradutor matemático (hipóteses), formulador (lema), crítico (contraexemplo), comparador (antecedentes), relator (registro). Papéis são tarefas; podem compartilhar dois agentes em etapas sucessivas. Não são necessários seis processos simultâneos.

## Escala

Ampliar somente após uma rodada completar com fontes realmente conferidas e uma saída útil. Registrar consultas consumidas, falhas, modelos, tempo e duplicatas. Três rodadas improdutivas suspendem a rota conforme o protocolo. Acordo entre modelos mede concordância de respostas, não verdade matemática.

## Modelos conferidos e adicionados — 28/11/2026

Consulta direta ao catálogo público do OpenRouter confirmou preço zero nos campos de preços retornados e suporte a ferramentas para quatro adições ao settings.json pessoal do Studio:

| Modelo exato | Papel sugerido, ainda não avaliado |
|---|---|
| `baidu/ernie-5.5-flash-preview:free` | Formulação alternativa e síntese |
| `nvidia/nemotron-3.5-super-vl:free` | Conferência visual de páginas renderizadas |
| `particle-ai/particle-1:free` | Revisão de implementações e testes |
| `recursive/flint-v1.0:free` | Segunda crítica de código e invariantes |

Nemotron 3 Ultra foi mantido como padrão. Os modelos previamente habilitados não foram removidos; alguns não constam mais no catálogo da consulta. Backup local privado criado antes da alteração. Nenhuma chave copiada, nenhuma inferência disparada, nenhum resultado de qualidade matemática medido. O catálogo foi registrado em `MODELOS_20261128.json` sem dados da conta.

No Studio, atualizar o catálogo e recarregar as configurações antes de selecionar modelos. Habilitar um modelo não o atribui automaticamente aos papéis da equipe. A escolha de cada papel e o teste funcional ainda estão pendentes. A política gratuita depende da rota e das cotas da conta. Modelos de código não substituem revisão matemática ou conferência de fontes.
