# Relatório técnico das novas entregas da Sprint 4

**Projeto:** ConectaLar — Sistema de Gestão Condominial  
**Atualizado em:** 29/11/2026  
**Prazo de entrega informado pelo grupo:** 02/12/2026  
**Branch local consultada:** `codex/sprint4-qualidade`  
**Hash-base observado:** `4359445a9dc35cb75b532f6d3f644e078a671970`  
**Finalidade:** registrar as novas implementações e execuções da Sprint 4. As correções documentais da Sprint 3 estão separadas em `docs/plano_correcao_sprint3.md`.

> Documento técnico de apoio em Markdown para integração no template institucional. O responsável pelo documento acadêmico deve atualizar o relatório formal para versão 5.0, revisar sumário/paginação e gerar o PDF. Não tratar este arquivo como substituto do template da faculdade.

## 1. Escopo desta entrega

A Sprint 4 consolida novas entregas técnicas e evidências do ConectaLar, incluindo o exercício do fluxo no PostgreSQL de teste, resultados de regressão, melhorias presentes no código e as validações ainda em andamento. As atividades de correção da documentação da Sprint 3 estão no plano próprio da Sprint 3; os resultados novos abaixo têm data própria e não são retrodatados.

## 2. Implementações presentes no código do projeto

Os itens desta tabela estão presentes na revisão local consultada. A atribuição de cada mudança a um commit/período específico deve ser confirmada por quem atualizar o histórico Git; a existência no código não define, por si só, em qual Sprint a mudança foi implementada.

| Área | Implementação | Verificação disponível |
| --- | --- | --- |
| Validação de cadastro e ocorrência | Regras de validação no servidor para campos e bloqueio de dados inválidos. | `app/services/validation_service.py`; testes em `tests/test_usuarios.py` e `tests/test_ocorrencias.py`. |
| Autenticação e autorização | Sessão de usuário e rotas administrativas limitadas ao perfil de síndico. | `app/auth/routes.py`, `app/utils/auth.py`, `tests/test_auth.py`. |
| Atualização de status | Mutação com POST/CSRF, validação do status e registro de falha. | `app/ocorrencias/routes.py`, `app/utils/csrf.py`, testes de ocorrências. |
| Dashboard | Busca, contadores e paginação de ocorrências. | `app/dashboard/routes.py`, `tests/test_dashboard.py`; também visível nas capturas desta execução. |
| Banco e migrações | Modelos SQLAlchemy e baseline Flask-Migrate/Alembic. | `app/models.py`, `migrations/versions/`, `migrations/README.md`. |
| Tratamento de falhas | Uso de logging e mensagens ao usuário sem expor detalhe técnico. | Rotas dos módulos em `app/`. |

## 3. Execução integrada no sistema e no PostgreSQL

### 3.1 Ambiente

- Aplicação local ConectaLar, aberta no navegador em `127.0.0.1:5000`.
- Base de dados de teste: `conecta_teste`, PostgreSQL local.
- `/healthz` retornou `{"status":"ok"}` segundo o executor.
- A tela do DBeaver mostra a base selecionada como `conecta_teste`. O nome salvo da conexão pode aparecer como `conectateste`; esse rótulo da conexão não é o nome real do banco.
- Hash-base local observado: `4359445a9dc35cb75b532f6d3f644e078a671970`; confirmar que o código da aplicação não mudou após a execução e registrar se o working tree tinha arquivos sem commit.
- Versão do PostgreSQL, nome do executor e fuso horário das capturas: não informados; completar se disponíveis.

### 3.2 Resultados observados nas capturas de 29/11/2026

| ID de execução | Cenário | Resultado observado | Captura |
| --- | --- | --- | --- |
| S4-PG-01 | Consultar usuários cadastrados | ID 1 tem perfil síndico; ID 2 tem perfil morador. | `docs/evidencias/sprint-04/01_usuarios_postgresql_2026-11-29.png` |
| S4-PG-02 | Consultar painel de ocorrências | Dashboard mostra 2 no total, 1 pendente, 0 em andamento e 1 resolvida. | `docs/evidencias/sprint-04/02_dashboard_ocorrencias_2026-11-29.png` |
| S4-PG-03 | Exibir lista no sistema | A lista contém as ocorrências IDs 1 e 2 com estados Pendente e Resolvido. | `docs/evidencias/sprint-04/03_ocorrencias_dashboard_2026-11-29.png` |
| S4-PG-04 | Consultar ocorrências no PostgreSQL | ID 1 “TESTE QUALIDADE SPRINT 3”, Pendente, `usuario_id=1`; ID 2 “TESTE QUALIDADE 2”, Resolvido, `usuario_id=1`. Horários na captura: 18:58:59.585 e 18:59:21.949. | `docs/evidencias/sprint-04/04_ocorrencias_postgresql_2026-11-29.png` |

As ocorrências das capturas estão relacionadas ao síndico (usuário ID 1), conforme `usuario_id`. O relatório não afirma que foram registradas pelo morador. A primeira ocorrência contém “Sprint 3” no título, mas foi criada em 29/11; usar a data real da execução ao descrevê-la.

### 3.3 Persistência após reinicialização — pendente

O executor informou que ainda não reiniciou o servidor. Portanto, as capturas provam a existência atual dos registros nas telas e nas consultas, mas **a recuperação após reinício ainda não está demonstrada**.

Para completar: parar e iniciar somente a aplicação de teste, consultar novamente os mesmos IDs 1 e 2 no banco e no dashboard, registrar a data/hora e anexar a saída. Se o critério de avaliação exigir criação por perfil morador, executar também um cenário separado autenticado como morador.

### 3.4 Segurança das evidências

`Usuarios.png`, que contém o resultado de `SELECT * FROM usuarios`, não foi incluída porque expõe hashes da coluna `senha`. A evidência substituta seleciona campos específicos. Não compartilhar hashes, senha, cookies, token, `.env` ou o PIN do debugger.

## 4. Regressão automatizada, estilo e desempenho

| Atividade | Resultado | Escopo/limite | Evidência |
| --- | --- | --- | --- |
| Suíte completa em 28/11 | 30 aprovados em 73,17 s; exit code 0. | Flask test client e SQLite em memória; não é integração PostgreSQL. | `docs/evidencias/sprint-04/pytest_2026-11-28.txt` |
| Ruff em 28/11 | Sem apontamentos. | Análise estática local. | Resultado registrado no plano de ação técnico. |
| `pip-audit` | Inconclusivo por indisponibilidade de acesso a `pypi.org`. | Não significa que as dependências estejam sem vulnerabilidades. | `docs/evidencias/sprint-04/pip_audit_2026-11-28.txt` |
| Diagnóstico local de desempenho | P95 10,779 ms no dashboard; 2,753 ms na criação de ocorrência. | 1.000 registros sintéticos, 30 repetições, 5 aquecimentos; Flask test client/SQLite em memória. Não comprova RQ07/MQ07 em PostgreSQL, navegador ou implantação. | `docs/evidencias/sprint-04/desempenho_local_2026-11-28.json` |

## 5. Novas entregas da Sprint 4 ainda a concluir

Estes itens pertencem à avaliação/entrega da Sprint 4; não são correções de redação do relatório da Sprint 3.

| Entrega | Estado | O que falta para aceite/evidência |
| --- | --- | --- |
| Persistência PostgreSQL | Parcialmente demonstrada. | Reiniciar aplicação e provar recuperação dos mesmos registros; completar consulta `JOIN` e metadados de ambiente. |
| Usabilidade (parecer: RQ05/MQ05) | Pendente. | Participantes autorizados, tarefas representativas, perfis, resultados, dificuldades, tempos e recomendações conforme métrica oficial. |
| Desempenho (parecer: RQ07/MQ07, até 2 s) | Parcial: diagnóstico exploratório SQLite já existe. | Medir operações em PostgreSQL/caminho real, pelo menos 10 repetições, registrar valores individuais e P95/condições. |
| Regressão D-01 a D-10 | Parcial: suíte local passou. | Revisar defeito a defeito, identificar versão e associar saída, card e critério. |
| Auditoria e segurança | Pendente/parcial. | Repetir auditoria com acesso de rede; revisar histórico de credenciais com segurança; verificar HTTPS/cookies no ambiente implantado. |
| Kanban e repositório | Pendente de dados do grupo. | Registrar evolução real dos cards, responsáveis, histórico Git e evidências. |
| Relatório institucional | Pendente da pessoa responsável pelo template. | Atualizar seções solicitadas, registrar versão formal 5.0, conferir sumário/paginação e exportar PDF. |

## 6. Distribuição para a equipe

Preencher nomes com os integrantes reais; a tabela não presume atribuição nem aceite:

| Responsável (preencher nome) | Entrega da Sprint 4 | Critério de conclusão | Evidência |
| --- | --- | --- | --- |
| Integrante que executou PostgreSQL | Reinício e reconsulta dos mesmos IDs; completar metadados da evidência. | Registros/status encontrados após reinício. | Consulta SQL, captura e ficha da execução. |
| Integrante de usabilidade | Avaliar tarefas com usuários autorizados. | Resultados reportados segundo critério oficial e anonimizados. | Protocolo e resultados por participante codificado. |
| Integrante técnico | Medição PostgreSQL e regressão D-01 a D-10. | Execuções identificadas por revisão e P95 calculado. | Logs/CSV, cards e hash. |
| Integrante do relatório/Trello | Atualizar relatório formal, Kanban e PDF. | Campos completos, status reais, sumário conferido e PDF revisado. | DOCX/PDF, capturas de Trello e Git. |

## 7. Fechamento da entrega

- **Prazo informado pelo grupo:** 02/12/2026. Conferir o horário no AVA.
- **Versão formal a registrar:** 5.0, conforme orientação da professora para Sprint 4.
- **Matriz RQ/MQ:** conferir contra a versão institucional; IDs do parecer e documento-base local divergem.
- **Template institucional:** este repositório contém o apoio técnico em Markdown; a versão final precisa ser integrada ao DOCX institucional e enviada em PDF.

### Referências internas

- Correções documentais exclusivas da Sprint 3: `docs/plano_correcao_sprint3.md`.
- Ficha e arquivos do fluxo PostgreSQL: `docs/evidencias/sprint-04/postgresql_fluxo_2026-11-29.md` e capturas da mesma pasta.
- Índice de evidências: `docs/evidencias/sprint-04/README.md`.
