# Sprint 1.5 — Experience Prototype & Visual Foundation

**Epic:** Product Experience

**Objetivo:**

Construir uma versão visual navegável do Cortex para validar a experiência antes de investir pesado no backend.

Ao final desta sprint você deve conseguir abrir o sistema e visualizar:

* Dashboard principal
* Estado do usuário
* Flow Score
* Objetivos
* WOOP
* Coach
* Insights
* Evolução

Mesmo que tudo esteja usando dados mockados.

---

# Filosofia

O Cortex não é:

```text
Todo App
Task Manager
Habit Tracker
```

O Cortex é:

```text
Personal Intelligence System
```

A interface deve transmitir:

```text
Clareza
Calma
Progresso
Inteligência
Momentum
```

Não produtividade tóxica.

---

# Entregável Principal

Criar um protótipo navegável.

Stack:

```text
NextJS
TypeScript
Tailwind
Shadcn
```

Dados:

```text
Mockados
```

Sem backend.

---

# Estrutura Inicial

```text
/app

/dashboard

/goals

/coach

/insights

/profile
```

---

# Página 1 — Dashboard

Essa será a home do Cortex.

Layout conceitual:

```text
┌─────────────────────────────┐
│ Bom dia, Aldry              │
│ Seu Flow está em alta       │
└─────────────────────────────┘

┌──────────┬──────────┬────────┐
│ Flow     │ Energia  │ Foco   │
│ 82       │ 78       │ 85     │
└──────────┴──────────┴────────┘

┌─────────────────────────────┐
│ Objetivo Principal          │
│ Tornar-se especialista K8s  │
│ ████████░░ 80%             │
└─────────────────────────────┘

┌─────────────────────────────┐
│ Coach Insight               │
│ Você performa melhor        │
│ entre 08:00 e 11:00         │
└─────────────────────────────┘

┌─────────────────────────────┐
│ Próxima ação recomendada    │
└─────────────────────────────┘
```

---

# Visualização Conceitual

Esse gráfico não é funcional ainda. Ele existe para orientar o design do dashboard.

---

# Página 2 — Goals

Objetivo:

Visualizar metas.

Card exemplo:

```text
Especialista Kubernetes

Progresso: 80%

Wish
Passar na CKA

Outcome
Atuar como especialista

Obstacle
Falta de consistência

Plan
1h por dia antes do trabalho
```

---

# Página 3 — Coach

Aqui o produto começa a ganhar personalidade.

Não é um chat genérico.

É um coach.

Exemplo:

```text
Bom dia.

Ontem você concluiu 3 sessões de foco.

Sua energia média aumentou 12%.

Existe uma oportunidade de avançar no objetivo
"Especialista Kubernetes".

Quer montar uma sessão de 45 minutos?
```

---

# Página 4 — Insights

Visualização dos padrões.

Cards:

```text
Melhor horário

08:00 - 11:00

Maior interrupção

Redes Sociais

Sessão média

52 minutos

Consistência

84%
```

---

# Página 5 — Perfil

Exibir:

```text
Objetivos
Preferências
Estilo de Coaching
Perfil Comportamental
```

---

# Design System

Criar:

```text
Flow Card
Metric Card
Coach Card
Goal Card
Insight Card
Section Header
```

---

# Critérios de Aceite

✓ Navegação funcional

✓ Dashboard visualmente atraente

✓ Design consistente

✓ Componentes reutilizáveis

✓ Dados mockados

✓ Sem integração backend

✓ Responsivo

✓ Aparência de produto real

---

# Resultado Esperado

Ao final dessa sprint você terá algo muito mais valioso do que um CRUD funcionando:

Você conseguirá olhar para o Cortex e responder:

> "Eu gostaria de usar isso todos os dias?"

Se a resposta for "não", é muito mais barato descobrir agora do que depois de construir 20 mil linhas de backend.


Flow score semanal

Exemplo de evolução do estado de flow do usuário ao longo da semana.

day	flow
Seg	62
Ter	68
Qua	74
Qui	79
Sex	82
Sáb	85
Dom	80