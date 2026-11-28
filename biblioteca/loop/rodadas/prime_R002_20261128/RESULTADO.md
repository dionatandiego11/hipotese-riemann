# R002 — falha de coordenação e encerramento

28/11/2026. Estado: inconclusivo para pesquisa; falha operacional observada.

O monitor registrou erro após 186,8 segundos. O supervisor criou tentativas de especialistas com modelos diferentes dos configurados para seus papéis. O runtime registrou `policy:model_not_allowed` e solicitou cancelamento; houve repetição de criação e cancelamento não confirmado em alguns filhos. Foram registrados nove filhos, em vez dos dois pretendidos.

Entre os identificadores tentados há aliases Gemini, Claude e DeepSeek que não constavam da seleção autorizada gratuita. Os eventos não demonstram se cada tentativa gerou inferência ou cobrança; não é possível garantir custo zero desta rodada. Conferência da atividade/faturamento da conta permanece pendente. Não foram lidas credenciais nem dados da conta para essa auditoria.

O limite de dois filhos e a restrição a modelos gratuitos estavam configurados, mas esta execução não demonstra prevenção efetiva antes de iniciar filhos. Não tratar a configuração como garantia de isolamento de modelo/custo. O teto de consultas também era instrução, não limite imposto externamente.

Nesta revisão foi chamado `/api/team/cancel`. O Studio confirmou `running=false` e `busy=false`; o estado da equipe permaneceu `error`, preservando a falha. Não houve nova rodada nem mudança para modelos pagos. A retomada externa fica suspensa até impedir admissões inválidas antes de qualquer chamada e verificar cancelamento de todos os filhos. Alternativa a avaliar: tarefas avulsas sem delegação recursiva, cada modelo fixado pelo controlador.

Não houve resultado científico consolidado/revisado. Os eventos e os estados originais permanecem preservados nesta pasta. R002 não fornece validação de hipóteses.
