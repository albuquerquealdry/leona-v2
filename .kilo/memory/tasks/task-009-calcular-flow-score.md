# TASK-009 — Calcular Flow Score

**Sprint**: 2
**Status**: Ready
**Prioridade**: P0
**Pontos de História**: 5
**Assignee**: TBD

## Aceitação

- [ ] Endpoint GET /users/{id}/flow-score criado e funcional
- [ ] FlowScoreCalculator service implementado
- [ ] Score normalizado entre 0-100
- [ ] Fórmula: + energia do check-in + duração média de foco - interrupções - estresse + consistência
- [ ] BehaviorSignal com SignalTypes enum (HIGH_ENERGY, LOW_ENERGY, PROCRASTINATION_RISK, FLOW_TENDENCY, FATIGUE_RISK, CONSISTENCY)
- [ ] Retorno inclui flow_score e signals
- [ ] Testes unitários criados e passando
- [ ] Cobertura de testes ≥ 85%

## Dependências

- TASK-006 — Iniciar Sessão de Foco
- TASK-007 — Finalizar Sessão de Foco
- TASK-008 — Registrar Interrupção

## Definição de Pronto

- [ ] Código implementado e commitado
- [ ] Testes passando
- [ ] Migration criada
- [ ] Documentação atualizada
- [ ] Sem TODOs críticos