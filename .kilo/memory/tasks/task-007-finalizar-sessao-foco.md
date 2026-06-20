# TASK-007 — Finalizar Sessão de Foco

**Sprint**: 2
**Status**: Ready
**Prioridade**: P0
**Pontos de História**: 3
**Assignee**: TBD

## Aceitação

- [ ] Endpoint POST /focus-sessions/{id}/finish criado e funcional
- [ ] duration_minutes calculado automaticamente (ended_at - started_at)
- [ ] Validação: ended_at > started_at e duration_minutes > 0
- [ ] Sessão não pode ser finalizada duas vezes
- [ ] Testes unitários criados e passando
- [ ] Cobertura de testes ≥ 85%

## Dependências

- TASK-006 — Iniciar Sessão de Foco

## Definição de Pronto

- [ ] Código implementado e commitado
- [ ] Testes passando
- [ ] Migration criada
- [ ] Documentação atualizada
- [ ] Sem TODOs críticos