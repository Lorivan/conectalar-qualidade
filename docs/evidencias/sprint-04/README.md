# Evidências Sprint 4

Use esta pasta para armazenar os prints e registros técnicos coletados na finalização da Sprint 4.

## Identificação da coleta

- **Data da coleta:** preencher na entrega
- **Ambiente usado:** local / homologação / produção assistida
- **Banco usado:** PostgreSQL ou URL/instância configurada
- **Commit da entrega:** preencher após o commit final
- **Responsável pela coleta:** preencher na entrega

## Evidências esperadas

| Arquivo | O que comprova | Status |
| --- | --- | --- |
| `01-login.png` | Tela inicial de autenticação | Pendente |
| `02-dashboard-inicial.png` | Acesso autenticado ao dashboard | Pendente |
| `03-cadastro-usuario.png` | Cadastro persistido de usuário | Pendente |
| `04-nova-ocorrencia.png` | Criação persistida de ocorrência | Pendente |
| `05-status-atualizado.png` | Atualização persistida do status da ocorrência | Pendente |
| `06-consulta-banco.png` | Consulta SQL comprovando persistência em `usuarios` e `ocorrencias` | Pendente |
| `07-healthcheck.png` | Saúde da aplicação e conexão com banco | Pendente |

## Consultas recomendadas para o print do banco

```sql
SELECT id, nome, email, unidade, tipo
FROM usuarios
ORDER BY id DESC
LIMIT 5;
```

```sql
SELECT o.id,
       o.titulo,
       o.status,
       o.data_criacao,
       u.nome AS autor,
       u.unidade
FROM ocorrencias o
JOIN usuarios u ON u.id = o.usuario_id
ORDER BY o.id DESC
LIMIT 5;
```


## Registros automatizados coletados em 28/11/2026

- `pytest_2026-11-28.txt`: suíte completa na revisão `4359445a9dc35cb75b532f6d3f644e078a671970`; 30 testes aprovados em 73,17 s, exit code 0. Ambiente: Flask test client e SQLite em memória. Isso não substitui validação integrada PostgreSQL/navegador.
- `desempenho_local_2026-11-28.json`: diagnóstico local com 30 repetições por operação, 5 aquecimentos e 1.000 registros sintéticos. P95: 10,779 ms em `GET /dashboard` e 2,753 ms em `POST /nova-ocorrencia`. O escopo é processo local, sem navegador, rede ou PostgreSQL.
- `postgres_leitura_2026-11-28.txt`: verificação read-only; `SELECT 1` respondeu e as tabelas `usuarios` e `ocorrencias` foram encontradas. Nenhuma gravação ou migração foi feita; confirmar que a base é isolada antes dos testes integrados.
- `postgresql_fluxo_2026-11-29.md`: ficha para o fluxo que o executor relata ter feito em `conecta_teste` (síndico, morador, duas ocorrências, uma resolvida). Ainda faltam a captura no repositório, as consultas SQL e a verificação depois do reinício.
- `01_usuarios_postgresql_2026-11-29.png` e `04_ocorrencias_postgresql_2026-11-29.png`: consultas no banco mostrando dois perfis e duas ocorrências; ambas as ocorrências têm `usuario_id=1`, o síndico. A imagem com `SELECT *` e hashes de senha foi excluída.
- `02_dashboard_ocorrencias_2026-11-29.png` e `03_ocorrencias_dashboard_2026-11-29.png`: dashboard mostra duas ocorrências, uma pendente e uma resolvida.
- `pip_audit_2026-11-28.txt`: auditoria inconclusiva porque o ambiente não conseguiu resolver/acessar `pypi.org`; não interpretar como aprovação ou ausência de vulnerabilidades.
- `scripts/medir_desempenho_sprint4.py` (na raiz do repositório): script reproduzível para o diagnóstico local.

## Relatório técnico para o grupo

`docs/relatorio_sprint4_entregas.md` registra apenas as novas entregas da Sprint 4. As correções documentais da Sprint 3 estão separadas em `docs/plano_correcao_sprint3.md`. Ambos são materiais de apoio em Markdown e não substituem o template institucional.

## Evidências ainda necessárias

Continuam pendentes a consulta SQL com `JOIN`, a recuperação dos mesmos dados após reiniciar a aplicação, testes de usabilidade com participantes e validação HTTPS. Registrar data, versão, responsável, ambiente, entrada, resultado esperado/observado e referência do critério em cada evidência. Não marcar validação integrada como concluída até obter esses registros.



