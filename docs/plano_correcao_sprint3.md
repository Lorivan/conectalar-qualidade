# Plano de correções documentais da Sprint 3

**Atualizado:** 29/11/2026  
**Escopo:** somente os ajustes do relatório e registros da Sprint 3 pedidos pela professora. As novas entregas da Sprint 4 estão no documento separado `docs/relatorio_sprint4_entregas.md`.

## Objetivo

Corrigir e completar os registros da Sprint 3 no relatório incremental, preservando os fatos e resultados da execução daquela sprint. Não inserir evidências de 29/11/2026 como se fossem resultados da Sprint 3.

## Correções a aplicar

| Ordem | Local no relatório | Ajuste da Sprint 3 | Situação/base disponível |
| --- | --- | --- | --- |
| 1 | Seção 1 — Controle de versões | Preservar a identificação formal: Sprint 1 = 2.0, Sprint 2 = 3.0, Sprint 3 = 4.0. Manter a nota de revisão de nomenclatura com datas comprováveis. | O relatório Markdown já registra 2.0/3.0/4.0. A pessoa do template confirma as datas efetivas de envio. |
| 2 | Sumário | Atualizar todos os títulos e a paginação no Word; verificar no PDF que 11.3 e demais seções correspondem às páginas reais. | A professora apontou 11.3 na p. 93, mas o sumário indicava p. 51. |
| 3 | Seção 6.3 / 11.3.4 — Cobertura e execução | Manter T03 para criação/consulta. Dar IDs de execução separados a atualização de status, CSRF, valor inválido e autorização. Distinguir cenário planejado de execução observada. | A tabela `S3-EX-01` a `S3-EX-09` está em `docs/relatorio_incremental_sprint1_sprint3.md`. |
| 4 | T02 — cadastro | Separar os casos de cadastro inválido demonstrado dos casos de obrigatoriedade de campos, duplicidade, persistência e mensagens ainda sem comprovação específica. | Não concluir que um teste genérico cobre todos esses cenários. |
| 5 | Seção 11.2.4 / rastreabilidade | Para cada execução, vincular ID do plano e ID de execução; incluir data, revisão, ambiente, entrada, esperado e observado. | Os 31/27/30 testes são totais de execuções históricas distintas. |
| 6 | Testes históricos | Manter 31 (Sprint 1), 27 (Sprint 2) e 30 (Sprint 3) como registros separados. Comparar listas de testes, revisão, ambiente e comando antes de inferir regressão/cobertura. | A comparação completa continua inconclusiva; o tempo da suíte não é tempo de resposta da aplicação. |
| 7 | Seção 9.1 — Integrantes | Identificar os quatro membros e explicar contribuição/acesso ao repositório com informação confirmada pelo grupo. | Nomes e funções devem ser fornecidos pela equipe; não inferir por commits. |
| 8 | Seção 9.2.4 — Evidência Git | Remover o texto de instrução que restou e inserir histórico Git real com legenda, data, branch, commit/PR e artefatos relacionados. | Confirmar hash/PR diretamente no repositório antes de publicar. |
| 9 | Seção 11.3.2 — Distribuição | Substituir “Equipe do projeto” pelos responsáveis reais, tarefas e critérios de aceite. | Atribuições aguardam confirmação dos quatro integrantes. |
| 10 | Seção 11.3.7 — Evidências | Apontar saídas identificáveis da Sprint 3; não reutilizar screenshots, SQL ou resultados da Sprint 4. | Log histórico: `docs/evidencias/sprint-03/pytest_2026-11-14.txt`. |
| 11 | Seção 11.3.8 — Validação | Identificar versão/hash, ambiente, pessoa validadora, critério, evidência e decisão. Marcar como parcial as verificações não executadas naquela sprint. | A suíte de 14/11 usou Flask test client e SQLite em memória. |
| 12 | Seção 11.2.9 / Retrospectiva Sprint 3 | Usar os quatro subtítulos institucionais e registrar aprendizados sobre teste isolado/integrado e composição das suítes. | Texto histórico deve se basear nos resultados de Sprint 3, sem reescrever a retrospectiva com eventos de Sprint 4. |
| 13 | Seção 10 — Cronograma | Preservar os períodos oficiais já aceitos e distingui-los dos prazos no AVA. | A professora informou que esta seção está correta; não alterar períodos sem cronograma oficial novo. |

## Texto sugerido para o objetivo detalhado da Sprint 3

> Avaliar a qualidade do ConectaLar na criação, consulta e atualização de ocorrências, na autenticação e autorização de usuários, e nos atributos de usabilidade, persistência e desempenho definidos na matriz de qualidade aprovada. Para isso, executar testes automatizados e análises identificados por versão, registrar resultados observados e evidências, verificar os efeitos das correções priorizadas e explicitar limitações dos ambientes utilizados. Os resultados devem subsidiar a decisão de aceite e o planejamento das validações integradas ainda necessárias.

**Antes de inserir:** conferir os IDs e nomes de atributos na matriz institucional. Há divergência entre os IDs RQ/MQ do documento local e os citados no parecer; não renumerar requisitos sem aprovação.

## Checklist de revisão da Sprint 3

- [ ] Conteúdo de Sprint 3 contém apenas resultados e datas daquele período.
- [ ] T03/RQ03, criação, consulta, atualização, CSRF, status inválido e autorização estão separados e rastreáveis.
- [ ] Resultados de T02 não generalizam além dos cenários comprovados.
- [ ] Totais 31/27/30 são históricos e comparação está qualificada como inconclusiva se as listas não forem obtidas.
- [ ] Quatro integrantes, contribuições, responsáveis e histórico Kanban foram confirmados pela equipe.
- [ ] Instruções residuais de preenchimento foram removidas e a figura Git real foi inserida.
- [ ] Sumário foi atualizado no template e conferido no PDF.
- [ ] A retrospectiva está nos quatro subtítulos requeridos.
- [ ] Calendário oficial foi preservado.

## Tarefas para os integrantes

| Papel a indicar pelo grupo | Tarefa | Evidência/resultado | Nome |
| --- | --- | --- | --- |
| Responsável pelo template | Integrar correções de conteúdo, sumário e PDF institucional. | DOCX e PDF revisados. | Preencher |
| Responsável pelo Trello | Comparar colunas e movimentos entre Sprints 2 e 3; atualizar estados reais. | Capturas/exportações datadas e cards atualizados. | Preencher |
| Responsável por Git/repositório | Confirmar membros, branch, commits e PRs; substituir instrução residual da figura. | Histórico contextualizado e identificação dos quatro integrantes. | Preencher |
| Revisor técnico | Conferir cada resultado de Sprint 3 contra log/código e matriz institucional. | Revisão dos IDs, limites e pendências. | Preencher |

## Referências

- Relatório incremental histórico: `docs/relatorio_incremental_sprint1_sprint3.md`.
- Feedback completo da professora: attachment enviado no chat em 29/11/2026.
- Relatório de novas entregas da Sprint 4: `docs/relatorio_sprint4_entregas.md`.
