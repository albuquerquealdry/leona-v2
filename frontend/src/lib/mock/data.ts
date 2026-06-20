export type TrendDirection = "up" | "down" | "stable";

export interface MetricData {
  label: string;
  value: number;
  max: number;
  unit?: string;
  trend: TrendDirection;
  trendValue: string;
}

export interface GoalData {
  id: string;
  title: string;
  progress: number;
  wish: string;
  outcome: string;
  obstacle: string;
  plan: string;
  category: string;
}

export interface InsightData {
  id: string;
  title: string;
  value: string;
  description: string;
  icon: string;
}

export interface CoachMessage {
  id: string;
  role: "coach" | "user";
  content: string;
  timestamp: string;
}

export interface FlowWeekData {
  day: string;
  flow: number;
}

export interface UserProfileData {
  name: string;
  email: string;
  timezone: string;
  occupation: string;
  ageRange: string;
  experienceLevel: string;
  coachingStyle: string;
  notificationFrequency: string;
  workSchedule: string;
  preferredFocusDuration: number;
}

export interface StreakData {
  currentStreak: number;
  totalDays: number;
  bestStreak: number;
  weeklyGrid: boolean[];
}

export interface BehaviorSignal {
  type: string;
  label: string;
  active: boolean;
  value?: number;
}

export interface NextAction {
  title: string;
  description: string;
  duration: string;
  type: "focus" | "rest" | "reflect";
}

export const mockUser: UserProfileData = {
  name: "Aldry",
  email: "aldry@example.com",
  timezone: "America/Recife",
  occupation: "Software Engineer",
  ageRange: "25-34",
  experienceLevel: "Senior",
  coachingStyle: "balanced",
  notificationFrequency: "daily",
  workSchedule: "morning",
  preferredFocusDuration: 45,
};

export const mockMetrics: MetricData[] = [
  {
    label: "Flow",
    value: 82,
    max: 100,
    trend: "up",
    trendValue: "+8%",
  },
  {
    label: "Energia",
    value: 78,
    max: 100,
    unit: "%",
    trend: "up",
    trendValue: "+12%",
  },
  {
    label: "Foco",
    value: 85,
    max: 100,
    unit: "%",
    trend: "stable",
    trendValue: "0%",
  },
  {
    label: "Motivação",
    value: 90,
    max: 100,
    unit: "%",
    trend: "up",
    trendValue: "+5%",
  },
  {
    label: "Consistência",
    value: 84,
    max: 100,
    unit: "%",
    trend: "up",
    trendValue: "+3%",
  },
];

export const mockGoals: GoalData[] = [
  {
    id: "goal-1",
    title: "Especialista Kubernetes",
    progress: 80,
    wish: "Passar na CKA",
    outcome: "Atuar como especialista em infraestrutura cloud-native",
    obstacle: "Falta de consistência nos estudos",
    plan: "1h por dia antes do trabalho, foco em laboratórios práticos",
    category: "Carreira",
  },
  {
    id: "goal-2",
    title: "Ler 24 livros em 2024",
    progress: 50,
    wish: "Expandir conhecimento",
    outcome: "Hábito de leitura sólido",
    obstacle: "Falta de tempo",
    plan: "30min antes de dormir",
    category: "Pessoal",
  },
  {
    id: "goal-3",
    title: "Correr 5km sem parar",
    progress: 65,
    wish: "Melhorar condicionamento",
    outcome: "Vida mais saudável",
    obstacle: "Falta de energia",
    plan: "3x por semana pela manhã",
    category: "Saúde",
  },
];

export const mockInsights: InsightData[] = [
  {
    id: "insight-1",
    title: "Melhor horário",
    value: "08:00 - 11:00",
    description: "Sua energia e foco estão no pico",
    icon: "clock",
  },
  {
    id: "insight-2",
    title: "Maior interrupção",
    value: "Redes Sociais",
    description: "38% das suas interrupções",
    icon: "alert",
  },
  {
    id: "insight-3",
    title: "Sessão média",
    value: "52 min",
    description: "Acima da média recomendada",
    icon: "timer",
  },
  {
    id: "insight-4",
    title: "Consistência",
    value: "84%",
    description: "Últimos 7 dias",
    icon: "trending",
  },
];

export const mockCoachMessages: CoachMessage[] = [
  {
    id: "msg-1",
    role: "coach",
    content:
      "Bom dia, Aldry. Ontem você concluiu 3 sessões de foco. Sua energia média aumentou 12%.",
    timestamp: "08:00",
  },
  {
    id: "msg-2",
    role: "coach",
    content:
      'Existe uma oportunidade de avançar no objetivo "Especialista Kubernetes". Quer montar uma sessão de 45 minutos?',
    timestamp: "08:01",
  },
  {
    id: "msg-3",
    role: "user",
    content: "Sim, vamos lá. Que horas sou mais produtivo?",
    timestamp: "08:05",
  },
  {
    id: "msg-4",
    role: "coach",
    content:
      "Seus dados mostram que você performa melhor entre 08:00 e 11:00. Recomendo começar agora.",
    timestamp: "08:06",
  },
];

export const mockFlowWeek: FlowWeekData[] = [
  { day: "Seg", flow: 62 },
  { day: "Ter", flow: 68 },
  { day: "Qua", flow: 74 },
  { day: "Qui", flow: 79 },
  { day: "Sex", flow: 82 },
  { day: "Sáb", flow: 85 },
  { day: "Dom", flow: 80 },
];

export const mockBehaviorSignals: BehaviorSignal[] = [
  { type: "HIGH_ENERGY", label: "Alta Energia", active: true, value: 78 },
  { type: "FLOW_TENDENCY", label: "Tendência ao Flow", active: true, value: 82 },
  { type: "CONSISTENCY", label: "Consistência", active: true, value: 84 },
  { type: "PROCRASTINATION_RISK", label: "Risco de Procrastinação", active: false, value: 35 },
  { type: "FATIGUE_RISK", label: "Risco de Fadiga", active: false, value: 20 },
];

export const mockStreak: StreakData = {
  currentStreak: 12,
  totalDays: 30,
  bestStreak: 21,
  weeklyGrid: [
    true, true, true, true, true, false, false,
    true, true, true, true, true, true, false,
    true, false, true, true, true, true, true,
    true, true, true, false, true, true, true,
    true, true,
  ],
};

export const mockNextAction: NextAction = {
  title: "Sessão de Foco — Kubernetes",
  description: "Laboratório prático: deployment com Helm e políticas de rede",
  duration: "45 min",
  type: "focus",
};

export const mockCoachInsight = {
  insight: "Hoje existe uma probabilidade elevada de foco profundo. As interrupções registradas diminuíram 18% em comparação à semana anterior. Seu melhor horário para Deep Work é entre 08:00 e 11:00.",
  avatar: "A",
  name: "Cortex Coach",
  role: "Assistente de Flow",
};
