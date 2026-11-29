# Evidência de fluxo integrado no PostgreSQL — 29/11/2026

## Identificação da execução

- **Data:** 29/11/2026
- **Horários visíveis nas consultas:** 18:58:59.585 e 18:59:21.949 (fuso não aparece na captura)
- **Aplicação:** ConectaLar; branch `codex/sprint4-qualidade`
- **Revisão/hash do Git:** HEAD local `4359445a9dc35cb75b532f6d3f644e078a671970`; confirmar que o código da aplicação não foi alterado depois desta execução. Havia alterações locais de documentação/scripts sem commit.
- **Ambiente:** local (`development`)
- **Banco:** `conecta_teste` (PostgreSQL local)
- **Versão do PostgreSQL:** preencher, se disponível
- **Responsável pela execução:** preencher nome
- **Evidências anexadas:** `01_usuarios_postgresql_2026-11-29.png`, `02_dashboard_ocorrencias_2026-11-29.png`, `03_ocorrencias_dashboard_2026-11-29.png`, `04_ocorrencias_postgresql_2026-11-29.png`

## Resultado informado pelo executor

| ID de execução | Cenário | Resultado informado | Estado documental |
| --- | --- | --- | --- |
| S4-PG-01 | Criar usuário inicial do tipo síndico | Usuário criado | ID 1, perfil `sindico`; consulta capturada. E-mail omitido desta ficha. |
| S4-PG-02 | Cadastrar morador | Morador cadastrado | ID 2, perfil `morador`; consulta capturada. E-mail omitido desta ficha. |
| S4-PG-03 | Registrar duas ocorrências | Duas ocorrências registradas e consultáveis no PostgreSQL | IDs 1 e 2; títulos “TESTE QUALIDADE SPRINT 3” e “TESTE QUALIDADE 2”; consulta capturada. Ambas com `usuario_id=1` (síndico). |
| S4-PG-04 | Atualizar status de uma ocorrência para “Resolvido” | Atualização realizada pelo síndico | ID 2 aparece como `Resolvido`; ID 1 permanece `Pendente`; dashboard mostra 2 ocorrências, 1 pendente e 1 resolvida. |
| S4-PG-05 | Consultar registros e relacionamento no PostgreSQL | Registros, status e relação por chave estrangeira confirmados | Consultas separadas de `usuarios` e `ocorrencias` capturadas; `usuario_id=1` corresponde ao síndico ID 1. Consulta com `JOIN` ainda recomendada para evidência direta. |
| S4-PG-06 | Reiniciar aplicação e recuperar os mesmos registros | Ainda não informado | Pendente |
| S4-PG-07 | Tentar atualização sem perfil autorizado | Ainda não informado | Pendente; não inferir da atualização válida |

As capturas anexadas mostram os registros e resultados descritos. Não foi informado que a aplicação foi reiniciada para recuperar os mesmos registros; portanto a persistência após reinício continua pendente. Como os dois registros de ocorrência têm `usuario_id=1`, estas capturas não demonstram criação de ocorrência pelo morador. O título da primeira ocorrência menciona “Sprint 3”, mas a data da execução é 29/11/2026; mantenha a data real ao relatar o cenário.

## Consultas para comprovar os registros

Executar no editor SQL conectado à base `conecta_teste`. Filtrar pelos e-mails fictícios e pelos títulos exclusivos usados durante a execução. Não anexar senhas, tokens ou e-mails pessoais.

```sql
SELECT id, nome, tipo, unidade
FROM usuarios
WHERE email IN ('<email-ficticio-sindico>', '<email-ficticio-morador>')
ORDER BY id;
```

```sql
SELECT o.id,
       o.titulo,
       o.status,
       o.data_criacao,
       o.usuario_id,
       u.tipo AS tipo_autor
FROM ocorrencias AS o
JOIN usuarios AS u ON u.id = o.usuario_id
WHERE o.titulo IN ('<titulo-ficticio-ocorrencia-1>', '<titulo-ficticio-ocorrencia-2>')
ORDER BY o.id;
```

As capturas de consulta foram fornecidas. Para a versão de envio, usar também uma consulta `JOIN` com os IDs das ocorrências e o autor; ocultar nomes/e-mails se forem dados reais. A evidência mais forte de persistência é consultar os mesmos IDs novamente depois de parar e iniciar a aplicação.

## Registro após reinício

- **Aplicação parada e iniciada novamente em:** não executado/informado até o momento
- **IDs de usuários recuperados:** preencher
- **IDs de ocorrências recuperados:** preencher
- **Status da ocorrência atualizada após reinício:** preencher
- **Resultado esperado:** registros e status permanecem no banco de teste
- **Resultado observado:** pendente
- **Conclusão:** aprovada / reprovada / inconclusiva
- **Arquivo(s) de evidência:** preencher

## Limites

Esta execução comprova apenas os fluxos realmente realizados no ambiente local PostgreSQL identificado acima. Não comprova avaliação de usabilidade com participantes, desempenho P95, HTTPS, segurança em produção ou execução em outro banco/ambiente.

## Capturas não utilizadas

`Usuarios.png` não foi copiada para a pasta de evidências porque a consulta `SELECT * FROM usuarios` expõe hashes de senha na grade de resultados. `Login.png` não foi usada como evidência do login concluído: exibe o formulário preenchido, mas não o resultado da autenticação. Em futuras capturas, selecionar somente campos necessários e não capturar hashes, senhas, tokens ou credenciais.
