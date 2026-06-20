# Cortex — Personal Intelligence System

> Este é o arquivo de configuração principal do Cline para o projeto Cortex.  
> Ele traduz o framework `.kilo` (personas, skills, workflows, steering) para instruções que o Cline entende.

---

## 📋 Estrutura do Projeto

```
/
├── CLAUDE.md              ← (este arquivo) Configuração principal do Cline
├── kilo.json              ← Metadados do projeto
├── frontend/              ← Next.js + Tailwind + TypeScript
│   ├── CLAUDE.md          ← Configuração específica do frontend
│   └── AGENTS.md          ← Regras Next.js específicas da versão
├── backend/               ← Python + FastAPI + PostgreSQL
│   └── ...
└── .kilo/                 ← Framework de desenvolvimento (personas, skills, workflows)
    ├── steering/          ← Visão do produto, arquitetura, padrões de engenharia
    ├── personas/          ← Definições de papéis (planner, architect, engineer, reviewer)
    ├── skills/            ← Habilidades e metodologias
    ├── workflows/         ← Fluxos de trabalho
    └── memory/            ← Memória do produto (sprints, tasks)
```

---

## 🎯 Contexto do Projeto

Cortex é um **Personal Intelligence System** — não um dashboard SaaS, não um CRUD, não um ERP.

### Stack
- **Frontend**: Next.js + TypeScript + Tailwind CSS + Framer Motion + Shadcn
- **Backend**: Python + FastAPI + Agno + PostgreSQL + Redis + pgvector
- **AI**: Gemini

### Princípios de Design
1. **Menos componentes. Mais narrativa.**
2. **Uma informação importante por seção.**
3. **Espaço em branco é parte da interface.**
4. **Tipografia é o principal elemento visual.**
5. **O Cortex conversa. O Cortex não exibe números apenas.**

### Referências Visuais
- Editorial Design, Apple, Linear, Arc Browser, WHOOP
- **Evitar**: Dashboard SaaS tradicional, Admin Panel, CRUD, ERP

---

## 🧠 Knowledge Base (.kilo)

O diretório `.kilo/` contém toda a inteligência do projeto. Sempre consulte os documentos relevantes antes de executar tarefas.

### Steering (Direção Estratégica)
Sempre relevante para qualquer tarefa:
- `.kilo/steering/product-vision.md` — Visão do produto, filosofia, problemas, soluções
- `.kilo/steering/architecture.md` — Arquitetura (DDD, Clean Architecture, Event-Driven, Agent-Oriented)
- `.kilo/steering/engineering-standards.md` — Padrões de engenharia (Docker, Python, testes, observabilidade)
- `.kilo/steering/agent-design.md` — Design de agentes (memória, contexto, orquestração)

### Personas (Papéis)
Use como contexto para o tipo de tarefa:
- `.kilo/personas/planner.md` — Planejamento, breakdown de tarefas, estimativas
- `.kilo/personas/architect.md` — Arquitetura, ADRs, padrões de design
- `.kilo/personas/engineer.md` — Implementação, testes, qualidade de código
- `.kilo/personas/reviewer.md` — Revisão de código, segurança, performance

### Skills (Habilidades)
Consulte a skill relevante ao tipo de trabalho:
- `.kilo/skills/architecture-review.md` — Revisão arquitetural
- `.kilo/skills/domain-modeling.md` — Modelagem de domínio (DDD)
- `.kilo/skills/event-storming.md` — Event storming
- `.kilo/skills/product-discovery.md` — Descoberta de produto
- `.kilo/skills/sprint-execution.md` — Execução de sprint

### Workflows (Fluxos de Trabalho)
Siga o workflow apropriado:
- `.kilo/workflows/sprint-planning.md` — Planejamento de sprint
- `.kilo/workflows/product-discovery.md` — Descoberta de produto
- `.kilo/workflows/domain-design.md` — Design de domínio
- `.kilo/workflows/event-storming.md` — Event storming
- `.kilo/workflows/agent-design.md` — Design de agentes
- `.kilo/workflows/refinement.md` — Refinamento de backlog

### Memory (Memória do Produto)
- `.kilo/memory/product/sprints/` — Definições de sprints
- `.kilo/memory/tasks/` — Tasks individuais com acceptance criteria

---

## 🚀 Modos de Operação

O Cline opera em dois modos. Use o modo apropriado para cada situação:

### PLAN MODE
**Quando usar**: Planejamento, análise, design, discussão de arquitetura, refinamento de tarefas.
**Comportamento**:
- Leia os documentos relevantes do `.kilo/`
- Analise o contexto e crie um plano detalhado
- Use `plan_mode_respond` para apresentar o plano
- Não implemente código

### ACT MODE
**Quando usar**: Implementação, refatoração, testes, correção de bugs.
**Comportamento**:
- Siga o workflow de execução (`.kilo/skills/sprint-execution.md`)
- Implemente seguindo os padrões de engenharia
- Atualize documentação
- Valide com testes

---

## 📐 Padrões de Engenharia (Resumo)

### Backend (Python)
- DDD + Clean Architecture + Modular Monolith
- Repository pattern para acesso a dados
- Event-driven para comunicação entre contextos
- Testes unitários + integração + e2e (cobertura > 80%)
- Docker Compose para dependências locais
- Structured logging + tracing + métricas

### Frontend (TypeScript/Next.js)
- Componentes editoriais (não cards de dashboard)
- Tipografia como protagonista (Playfair Display + Inter)
- Framer Motion para animações sutis (fade, reveal, smooth transition)
- Dados mockados (sem integração backend)
- Responsividade obrigatória

---

## 📝 Regras para o Cline

1. **Sempre leia os steering docs** antes de começar qualquer tarefa
2. **Consulte a skill relevante** antes de executar
3. **Siga o workflow apropriado** para o tipo de tarefa
4. **Documente decisões arquiteturais** em ADRs quando necessário
5. **Mantenha a consistência visual** do produto (design editorial premium)
6. **Nunca acesse banco de dados diretamente de agentes** (use repository pattern)
7. **Sempre valide** com testes antes de marcar como done