@../CLAUDE.md

<!-- BEGIN:nextjs-agent-rules -->
# This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` before writing any code. Heed deprecation notices.
<!-- END:nextjs-agent-rules -->

# Frontend-Specific Rules

## Design System
- **Tipografia protagonista**: Playfair Display (serif, para headlines) + Inter (sans-serif, para interface)
- **Escala tipográfica**: display-xl (7rem), display-lg (4rem), heading-xl (2.5rem), heading-lg (2rem), heading (1.5rem), body-lg, body, caption, small
- **Cores**: Paleta neutra com acentos suaves (variáveis CSS em oklch)
- **Espaçamento generoso** — conteúdo centralizado, max-width 1200px
- **Editorial dividers** — bordas horizontais sutis entre seções

## Componentes
Use os componentes editoriais em `src/components/editorial/`:
- `HeroSection` — Primeira dobra com saudação + nome + narrativa
- `NarrativeMetric` — Bloco editorial com label, valor grande e narrativa
- `GoalNarrative` — Exibição WOOP com progresso minimalista (linha de 2px)
- `CoachInsight` — Seção estilo artigo com insight em heading
- `FlowTimeline` — Visualização minimalista em barras verticais animadas
- `EditorialSection` — Seção com fade/reveal via Framer Motion
- `PageHeader` — Cabeçalho de página editorial
- `MetricHighlight` — Bloco com label, valor heading-xl e narrativa

## Animações
- Framer Motion para fade, reveal, smooth transitions
- Animações ao scroll com `whileInView`
- Sidebar com indicador animado `layoutId` (spring)
- Evitar efeitos chamativos

## Páginas
- **Dashboard**: Hero → Momentum → Goal → Coach Insight → Flow Timeline → Insights
- **Goals**: Cada objetivo como estudo de caso editorial com WOOP completo
- **Coach**: Experiência conversacional (NÃO é chat) — mensagens como blocos de texto
- **Insights**: Storytelling comportamental
- **Profile**: Layout editorial com identidade, preferências, perfil

## Estrutura de Arquivos (Frontend)
```
frontend/src/
├── app/
│   ├── globals.css        ← Design tokens, tipografia, utilities
│   ├── layout.tsx         ← Root layout (fontes, meta)
│   ├── page.tsx           ← Redirect para /dashboard
│   └── (app)/
│       ├── layout.tsx     ← AppLayout wrapper
│       ├── dashboard/
│       ├── goals/
│       ├── coach/
│       ├── insights/
│       └── profile/
├── components/
│   ├── editorial/         ← Componentes editoriais
│   └── layout/            ← Sidebar, AppLayout
└── lib/
    └── mock/data.ts       ← Dados mockados