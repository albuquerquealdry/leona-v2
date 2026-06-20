export interface FlowSession {
  id: string;
  date: string;
  startTime: string;
  endTime: string;
  duration: number; // minutes
  flowScore: number;
  energyBefore: number;
  energyAfter: number;
  focusLevel: number;
  taskType: "deep" | "shallow" | "creative" | "learning";
  interruptions: number;
  notes: string;
}

export interface FlowTrigger {
  id: string;
  label: string;
  active: boolean;
  count: number;
  avgScore: number;
}

export interface FlowBlocker {
  id: string;
  label: string;
  active: boolean;
  frequency: number;
  impact: "high" | "medium" | "low";
}

export interface DailyPattern {
  hour: number;
  avgFlow: number;
  sessions: number;
}

export interface FlowMilestone {
  id: string;
  title: string;
  achieved: boolean;
  date?: string;
  description: string;
}

export const mockFlowSessions: FlowSession[] = [
  {
    id: "session-1",
    date: "2026-06-19",
    startTime: "08:15",
    endTime: "09:00",
    duration: 45,
    flowScore: 88,
    energyBefore: 72,
    energyAfter: 65,
    focusLevel: 92,
    taskType: "deep",
    interruptions: 1,
    notes: "Sessão muito produtiva. Código fluiu naturalmente.",
  },
  {
    id: "session-2",
    date: "2026-06-19",
    startTime: "10:30",
    endTime: "11:15",
    duration: 45,
    flowScore: 84,
    energyBefore: 68,
    energyAfter: 60,
    focusLevel: 85,
    taskType: "learning",
    interruptions: 2,
    notes: "Estudo de Kubernetes — conceitos de rede.",
  },
  {
    id: "session-3",
    date: "2026-06-18",
    startTime: "08:00",
    endTime: "09:00",
    duration: 60,
    flowScore: 92,
    energyBefore: 78,
    energyAfter: 70,
    focusLevel: 95,
    taskType: "deep",
    interruptions: 0,
    notes: "Flow total. Melhor sessão da semana.",
  },
  {
    id: "session-4",
    date: "2026-06-18",
    startTime: "14:00",
    endTime: "14:30",
    duration: 30,
    flowScore: 65,
    energyBefore: 55,
    energyAfter: 50,
    focusLevel: 60,
    taskType: "shallow",
    interruptions: 3,
    notes: "Pós-almoço, dificuldade de concentração.",
  },
  {
    id: "session-5",
    date: "2026-06-17",
    startTime: "08:30",
    endTime: "09:15",
    duration: 45,
    flowScore: 78,
    energyBefore: 70,
    energyAfter: 68,
    focusLevel: 80,
    taskType: "creative",
    interruptions: 1,
    notes: "Planejamento de arquitetura. Boa sessão.",
  },
  {
    id: "session-6",
    date: "2026-06-17",
    startTime: "11:00",
    endTime: "11:45",
    duration: 45,
    flowScore: 82,
    energyBefore: 65,
    energyAfter: 62,
    focusLevel: 84,
    taskType: "deep",
    interruptions: 1,
    notes: "Code review e implementação.",
  },
  {
    id: "session-7",
    date: "2026-06-16",
    startTime: "08:00",
    endTime: "08:45",
    duration: 45,
    flowScore: 76,
    energyBefore: 60,
    energyAfter: 58,
    focusLevel: 72,
    taskType: "deep",
    interruptions: 3,
    notes: "Começo devagar, mas engrenou no meio.",
  },
];

export const mockFlowTriggers: FlowTrigger[] = [
  { id: "trig-1", label: "Música ambiente Lo-Fi", active: true, count: 12, avgScore: 86 },
  { id: "trig-2", label: "Manhã cedo (06h-09h)", active: true, count: 18, avgScore: 84 },
  { id: "trig-3", label: "Café preparado", active: true, count: 15, avgScore: 82 },
  { id: "trig-4", label: "Notion aberto com tarefas", active: true, count: 10, avgScore: 80 },
  { id: "trig-5", label: "Pomodoro 45/15", active: true, count: 8, avgScore: 78 },
];

export const mockFlowBlockers: FlowBlocker[] = [
  { id: "block-1", label: "Notificações do celular", active: true, frequency: 8, impact: "high" },
  { id: "block-2", label: "Pós-almoço (13h-15h)", active: true, frequency: 5, impact: "medium" },
  { id: "block-3", label: "Reuniões não agendadas", active: true, frequency: 3, impact: "high" },
  { id: "block-4", label: "Redes sociais", active: true, frequency: 6, impact: "medium" },
];

export const mockDailyPatterns: DailyPattern[] = [
  { hour: 6, avgFlow: 75, sessions: 3 },
  { hour: 7, avgFlow: 80, sessions: 5 },
  { hour: 8, avgFlow: 88, sessions: 12 },
  { hour: 9, avgFlow: 86, sessions: 10 },
  { hour: 10, avgFlow: 84, sessions: 8 },
  { hour: 11, avgFlow: 78, sessions: 6 },
  { hour: 12, avgFlow: 60, sessions: 2 },
  { hour: 13, avgFlow: 55, sessions: 3 },
  { hour: 14, avgFlow: 58, sessions: 4 },
  { hour: 15, avgFlow: 65, sessions: 3 },
  { hour: 16, avgFlow: 72, sessions: 4 },
  { hour: 17, avgFlow: 70, sessions: 3 },
  { hour: 18, avgFlow: 68, sessions: 2 },
  { hour: 19, avgFlow: 72, sessions: 1 },
  { hour: 20, avgFlow: 65, sessions: 1 },
];

export const mockFlowMilestones: FlowMilestone[] = [
  {
    id: "mile-1",
    title: "Primeira Sessão",
    achieved: true,
    date: "2026-05-01",
    description: "Primeira sessão de foco registrada",
  },
  {
    id: "mile-2",
    title: "10 Horas de Foco",
    achieved: true,
    date: "2026-05-10",
    description: "Acumulou 10 horas de foco profundo",
  },
  {
    id: "mile-3",
    title: "Streak de 7 Dias",
    achieved: true,
    date: "2026-05-15",
    description: "Manteve sessões por 7 dias consecutivos",
  },
  {
    id: "mile-4",
    title: "Score 90+",
    achieved: true,
    date: "2026-05-20",
    description: "Alcançou flow score acima de 90",
  },
  {
    id: "mile-5",
    title: "50 Horas Acumuladas",
    achieved: false,
    description: "Acumule 50 horas de foco profundo (42h atualmente)",
  },
  {
    id: "mile-6",
    title: "Mestre do Flow",
    achieved: false,
    description: "Mantenha média de flow >85 por 30 dias",
  },
];