Sprint 2 — Flow & Behavior Intelligence

Epic: EPIC-002 — User Intelligence
Status: Ready
Prioridade: P0
Duração sugerida: 1 a 2 semanas

Objetivo da Sprint

Evoluir o User Intelligence de um sistema de cadastro para um sistema capaz de inferir padrões comportamentais.

Ao final desta sprint, o Cortex deverá ser capaz de:

Registrar sessões de foco
Registrar interrupções
Identificar padrões de energia
Calcular indicadores comportamentais iniciais
Produzir sinais que serão consumidos futuramente pelos agentes

Importante:

Ainda não implementaremos IA generativa, Agno ou Gemini.

Esta sprint prepara os dados necessários para que os futuros agentes consigam operar.

Contexto

Na Sprint 1 o Cortex passou a conhecer o usuário.

Agora ele precisa responder perguntas como:

Quais horários o usuário produz melhor?

Quando sua energia cai?

Quais fatores quebram o Flow?

Quanto tempo ele consegue permanecer focado?

Quais padrões precedem procrastinação?
Visão Arquitetural
Daily Check-ins
         │
         ▼
 Focus Sessions
         │
         ▼
 Interruptions
         │
         ▼
 Behavior Analysis
         │
         ▼
 Flow Signals
         │
         ▼
 Context Engine
Escopo

Incluído:

Focus Sessions
Interruptions
Behavior Signals
Flow Score v1
Context Engine v1

Não incluído:

Agentes
Gemini
Agno
Nudges automáticos
Coaching
Novos Domínios

Criar:

FocusSession
Interruption
BehaviorSignal
FlowScore
Aggregate Root
FocusSession

Representa um período de trabalho focado.

Campos:

id
user_id
started_at
ended_at
duration_minutes
task_description
session_type
created_at
Regras
duration_minutes > 0
ended_at > started_at
Session Types

Criar enum:

DEEP_WORK
LEARNING
PLANNING
EXECUTION
MEETING
Interruption

Representa eventos que quebram o foco.

Campos:

id
focus_session_id
type
severity
description
created_at
Interruption Types

Criar enum:

PHONE
SOCIAL_MEDIA
MEETING
FATIGUE
EXTERNAL
UNKNOWN
Severity

Escala:

LOW
MEDIUM
HIGH
BehaviorSignal

Representa padrões inferidos.

Campos:

id
user_id
signal_type
score
metadata
created_at
Signal Types

Criar enum:

HIGH_ENERGY
LOW_ENERGY
PROCRASTINATION_RISK
FLOW_TENDENCY
FATIGUE_RISK
CONSISTENCY
Flow Score v1

Criar serviço:

FlowScoreCalculator

Objetivo:

Calcular score entre:

0 - 100
Fórmula Inicial

A primeira versão não precisa usar IA.

Exemplo:

+ Energia do check-in

+ Duração média de foco

- Número de interrupções

- Nível de estresse

+ Consistência diária

Normalizar resultado:

0 - 100

Documentar claramente que se trata de uma heurística inicial.

Casos de Uso
UC-006 — Iniciar Sessão de Foco

Entrada:

{
  "task_description": "Estudar Kubernetes",
  "session_type": "LEARNING"
}

Saída:

{
  "session_id": "uuid"
}
UC-007 — Finalizar Sessão de Foco

Entrada:

{
  "ended_at": "timestamp"
}

Sistema calcula:

duration_minutes
UC-008 — Registrar Interrupção

Entrada:

{
  "type": "PHONE",
  "severity": "HIGH",
  "description": "Instagram"
}
UC-009 — Calcular Flow Score

Retornar:

{
  "flow_score": 78,
  "signals": [
    "HIGH_ENERGY",
    "FLOW_TENDENCY"
  ]
}
UC-010 — Recuperar Insights Comportamentais

Retornar:

{
  "best_focus_hours": [
    "08:00-10:00"
  ],
  "average_session_duration": 42,
  "top_interruptions": [
    "PHONE"
  ],
  "consistency_score": 85
}
Eventos de Domínio

Criar:

FocusSessionStarted
FocusSessionEnded
InterruptionRegistered
FlowScoreCalculated
BehaviorSignalCreated

Os eventos ainda não precisam ser publicados.

Devem existir como contratos de domínio.

APIs Esperadas
POST /users/{id}/focus-sessions

POST /focus-sessions/{id}/finish

POST /focus-sessions/{id}/interruptions

GET /users/{id}/flow-score

GET /users/{id}/insights
Persistência

Criar tabelas:

focus_sessions
interruptions
behavior_signals
flow_scores

Criar índices:

user_id
created_at
session_type
signal_type
Context Engine v1

Expandir endpoint:

GET /users/{id}/context

Adicionar:

{
  "flow_score": 78,
  "behavior_signals": [],
  "latest_focus_session": {},
  "insights": {}
}

Objetivo:

Preparar o contexto para futuros agentes.

Observabilidade

Adicionar métricas:

focus_sessions_total
interruptions_total
flow_score_calculations_total

Criar logs estruturados para:

início de sessão
fim de sessão
interrupções
cálculo de score
Testes

Cobertura mínima:

85%

Validar:

criação de sessão
finalização de sessão
interrupção inválida
cálculo do Flow Score
geração de insights
agregação no Context Engine
Critérios de Aceite

✓ Sessões de foco funcionam

✓ Interrupções são registradas

✓ Flow Score é calculado

✓ Insights são produzidos

✓ Context Engine retorna novos dados

✓ Testes passam

✓ Docker Compose continua funcionando

✓ Logs estruturados ativos

Definition of Done

Uma task só pode ir para Done quando:

✓ Código implementado

✓ Testes passando

✓ Migration criada

✓ Documentação atualizada

✓ Revisão arquitetural aprovada

✓ Sem débitos críticos