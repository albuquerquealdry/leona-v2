Sprint 1 — User Intelligence Foundation

Epic: EPIC-002 — User Intelligence
Status: Ready
Prioridade: P0
Duração sugerida: 1 a 2 semanas

Objetivo da Sprint

Construir o primeiro domínio funcional do Cortex: User Intelligence.

O User Intelligence é o coração do Cortex. Todos os demais domínios dependem dele.

Sem User Intelligence não é possível:

Calcular Flow
Gerar Nudges
Aplicar WOOP
Fazer Coaching
Criar Gamificação
Adaptar o comportamento do sistema

O objetivo desta sprint é permitir que o Cortex comece a entender profundamente o usuário.

Esta sprint implementa código real.

Visão Arquitetural
User
  ↓
User Profile
  ↓
Preferences
  ↓
Behavior Profile
  ↓
Energy Profile
  ↓
Focus Profile
  ↓
Context Engine
Objetivos de Negócio

Ao final da sprint, o sistema deve ser capaz de:

Criar usuários.
Armazenar perfil inicial.
Persistir preferências.
Registrar check-ins.
Calcular sinais comportamentais básicos.
Disponibilizar contexto para futuros agentes.
Escopo

Incluído:

Backend FastAPI
PostgreSQL
SQLAlchemy
Alembic
Docker Compose
APIs REST
Testes
Observabilidade básica
Context Engine inicial

Não incluído:

Agentes
Gemini
Agno
Embeddings
pgvector
Frontend
Estrutura Esperada
backend/

src/

core/
domain/
application/
infrastructure/
api/

modules/
    user_intelligence/

        domain/
            entities/
            value_objects/
            events/
            repositories/

        application/
            use_cases/
            dto/

        infrastructure/
            persistence/
            mappers/

        api/
            routes/
            schemas/

tests/
Modelo de Domínio
Aggregate Root
User
Entidades
User

Responsável por representar o usuário do sistema.

Campos:

id
email
name
timezone
created_at
updated_at
status
UserProfile

Representa características pessoais.

Campos:

user_id
occupation
age_range
goals_summary
experience_level
UserPreferences

Representa preferências do usuário.

Campos:

user_id
coaching_style
notification_frequency
work_schedule
preferred_focus_duration
DailyCheckIn

Representa estado diário do usuário.

Campos:

id
user_id
energy_level
mood_level
stress_level
motivation_level
notes
created_at

Escala:

1-10
Value Objects

Criar:

EnergyLevel
MoodLevel
StressLevel
MotivationLevel

Regras:

mínimo: 1
máximo: 10

Lançar erro quando inválido.

Eventos de Domínio

Criar:

UserCreated
ProfileUpdated
PreferencesUpdated
DailyCheckInCreated

Os eventos ainda não precisam ser publicados.

Devem existir como contrato de domínio.

Casos de Uso
UC-001 — Criar Usuário

Entrada:

{
  "name": "Aldry",
  "email": "aldry@example.com",
  "timezone": "America/Recife"
}

Saída:

{
  "id": "uuid"
}

Regras:

Email único
Timezone obrigatória
UUID gerado automaticamente
UC-002 — Atualizar Perfil

Permitir atualizar:

occupation
age_range
goals_summary
experience_level
UC-003 — Atualizar Preferências

Permitir configurar:

coaching_style
notification_frequency
preferred_focus_duration
UC-004 — Criar Check-in Diário

Registrar:

energia
humor
estresse
motivação
anotações
UC-005 — Recuperar Contexto do Usuário

Retornar:

{
  "user": {},
  "profile": {},
  "preferences": {},
  "latest_checkin": {}
}

Este endpoint será consumido futuramente pelo Context Engine.

APIs Esperadas
POST   /users
GET    /users/{id}

PUT    /users/{id}/profile

PUT    /users/{id}/preferences

POST   /users/{id}/checkins

GET    /users/{id}/context
Persistência

Utilizar:

PostgreSQL

Criar migrations utilizando:

Alembic
Tabelas Esperadas
users
user_profiles
user_preferences
daily_checkins

Criar índices para:

email
user_id
created_at
Docker

Atualizar:

docker/compose.dev.yml

Adicionar:

postgres
backend

Requisitos:

volumes persistentes
healthcheck
variáveis de ambiente

Nenhuma instalação local deve ser necessária.

Observabilidade

Adicionar:

structured logging
request id
health endpoint

Criar:

GET /health

Resposta:

{
  "status": "healthy"
}
Testes

Cobertura mínima:

80%

Criar:

Unit tests
Integration tests

Validar:

criação de usuário
email duplicado
check-in inválido
contexto do usuário
Critérios de Aceite

A sprint será aceita quando:

✓ Backend subir via Docker Compose

✓ Migrations executarem corretamente

✓ APIs funcionarem

✓ Testes passarem

✓ Cobertura mínima atingida

✓ Context endpoint retornar dados agregados

✓ Logs estruturados funcionando

✓ Health endpoint funcionando

Definition of Done

Uma task somente poderá ir para Done se:

✓ Código implementado

✓ Testes passando

✓ Migrations criadas

✓ Docker atualizado

✓ Documentação atualizada

✓ Sem TODOs críticos

✓ Revisão arquitetural aprovada