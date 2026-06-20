"use client";

import { motion } from "framer-motion";
import {
  Activity,
  Clock,
  Zap,
  TrendingUp,
  Brain,
  Target,
  Sparkles,
  Play,
  AlertTriangle,
  CheckCircle2,
  Lock,
  ArrowUp,
  Timer,
  ListChecks,
  BarChart3,
} from "lucide-react";
import {
  mockFlowSessions,
  mockFlowTriggers,
  mockFlowBlockers,
  mockDailyPatterns,
  mockFlowMilestones,
} from "@/lib/mock/flow-data";

const taskTypeConfig = {
  deep: { label: "Deep Work", color: "text-accent", bg: "bg-accent/10" },
  shallow: { label: "Shallow", color: "text-yellow-500", bg: "bg-yellow-50" },
  creative: { label: "Criativo", color: "text-violet-500", bg: "bg-violet-50" },
  learning: { label: "Aprendizado", color: "text-blue-500", bg: "bg-blue-50" },
};

function StatCard({
  icon: Icon,
  label,
  value,
  sub,
  delay = 0,
}: {
  icon: any;
  label: string;
  value: string;
  sub?: string;
  delay?: number;
}) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 16 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4, delay, ease: "easeOut" }}
      className="rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-5 shadow-sm"
    >
      <div className="flex items-center gap-3 mb-3">
        <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-accent/10">
          <Icon className="h-4 w-4 text-accent" />
        </div>
        <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/70">
          {label}
        </span>
      </div>
      <p className="text-2xl font-bold tracking-tight text-foreground">{value}</p>
      {sub && <p className="text-xs text-muted-foreground mt-1">{sub}</p>}
    </motion.div>
  );
}

function FlowScoreBadge({ score }: { score: number }) {
  const color =
    score >= 85 ? "text-accent bg-accent/10" :
    score >= 70 ? "text-emerald-500 bg-emerald-50" :
    score >= 55 ? "text-yellow-500 bg-yellow-50" :
    "text-red-500 bg-red-50";
  return (
    <span className={`text-xs font-semibold px-2 py-0.5 rounded-full ${color}`}>
      {score}
    </span>
  );
}

export default function FlowPage() {
  const totalSessions = mockFlowSessions.length;
  const totalMinutes = mockFlowSessions.reduce((acc, s) => acc + s.duration, 0);
  const avgFlow = Math.round(
    mockFlowSessions.reduce((acc, s) => acc + s.flowScore, 0) / totalSessions
  );
  const bestFlow = Math.max(...mockFlowSessions.map((s) => s.flowScore));
  const totalInterruptions = mockFlowSessions.reduce(
    (acc, s) => acc + s.interruptions,
    0
  );

  return (
    <div className="space-y-10">
      {/* 🎯 Hero */}
      <motion.section
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, ease: "easeOut" }}
        className="relative"
      >
        <div className="flex items-center gap-2 mb-3">
          <Activity className="h-4 w-4 text-accent" />
          <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/60">
            Flow Analytics
          </span>
        </div>
        <h1 className="text-display-lg md:text-heading-xl font-serif tracking-tight leading-[1.1] max-w-[700px]">
          Seu laboratório de{" "}
          <span className="text-accent italic">Flow</span>
        </h1>
        <p className="text-body-lg text-muted-foreground max-w-[550px] mt-4 leading-relaxed">
          Analise seus padrões, entenda o que te leva ao flow e identifique os
          bloqueios que impedem sua melhor performance.
        </p>
      </motion.section>

      {/* 📊 Stats Grid */}
      <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
        <StatCard
          icon={Timer}
          label="Sessões"
          value={String(totalSessions)}
          sub="últimos 7 dias"
          delay={0.05}
        />
        <StatCard
          icon={Clock}
          label="Horas de Foco"
          value={`${Math.round(totalMinutes / 60)}h${totalMinutes % 60}m`}
          sub="total acumulado"
          delay={0.1}
        />
        <StatCard
          icon={Brain}
          label="Flow Médio"
          value={String(avgFlow)}
          sub={`melhor: ${bestFlow}`}
          delay={0.15}
        />
        <StatCard
          icon={AlertTriangle}
          label="Interrupções"
          value={String(totalInterruptions)}
          sub="média de 1.4/sessão"
          delay={0.2}
        />
      </div>

      {/* 🚀 Start Session CTA */}
      <motion.div
        initial={{ opacity: 0, y: 16 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.15 }}
        className="rounded-2xl dark-card p-8 relative overflow-hidden"
      >
        <div className="absolute inset-0 bg-gradient-to-r from-accent/5 via-transparent to-transparent" />
        <div className="relative z-10 flex flex-col sm:flex-row items-start sm:items-center justify-between gap-4">
          <div>
            <h2 className="text-xl font-semibold text-white">
              Iniciar Sessão de Foco
            </h2>
            <p className="text-sm text-white/60 mt-1">
              Modo Pomodoro 45 minutos com rastreamento de flow
            </p>
          </div>
          <button className="flex items-center gap-2 px-6 py-3 rounded-xl bg-accent text-accent-foreground font-semibold hover:bg-accent/90 transition-colors shadow-lg shadow-accent/20">
            <Play className="h-4 w-4" />
            Começar Agora
          </button>
        </div>
      </motion.div>

      {/* ⏱ Sessões Recentes + ⚡ Padrão Diário */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Sessões */}
        <motion.div
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.2 }}
          className="rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-6 shadow-sm"
        >
          <div className="flex items-center gap-2 mb-5">
            <ListChecks className="h-4 w-4 text-accent" />
            <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/70">
              Sessões Recentes
            </span>
          </div>

          <div className="space-y-3">
            {mockFlowSessions.map((session) => {
              const config = taskTypeConfig[session.taskType];
              return (
                <div
                  key={session.id}
                  className="flex items-center gap-4 p-3 rounded-xl border border-border/30 bg-white/50 hover:bg-accent/5 transition-colors"
                >
                  {/* Score */}
                  <FlowScoreBadge score={session.flowScore} />

                  {/* Info */}
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center gap-2">
                      <span className="text-sm font-medium text-foreground">
                        {session.startTime} - {session.endTime}
                      </span>
                      <span
                        className={`text-[10px] font-medium px-1.5 py-0.5 rounded-full ${config.bg} ${config.color}`}
                      >
                        {config.label}
                      </span>
                    </div>
                    <p className="text-xs text-muted-foreground mt-0.5 truncate">
                      {session.notes}
                    </p>
                  </div>

                  {/* Duration + interruptions */}
                  <div className="text-right shrink-0">
                    <p className="text-xs font-medium text-foreground">
                      {session.duration}min
                    </p>
                    <p className="text-[10px] text-muted-foreground">
                      {session.interruptions} interrupções
                    </p>
                  </div>
                </div>
              );
            })}
          </div>
        </motion.div>

        {/* Padrão Diário */}
        <motion.div
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.25 }}
          className="rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-6 shadow-sm"
        >
          <div className="flex items-center gap-2 mb-5">
            <BarChart3 className="h-4 w-4 text-accent" />
            <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/70">
              Padrão Diário de Flow
            </span>
          </div>

          <div className="space-y-2">
            {mockDailyPatterns.map((pattern) => {
              const intensity = pattern.avgFlow / 100;
              return (
                <div key={pattern.hour} className="flex items-center gap-3">
                  <span className="text-xs font-medium text-muted-foreground w-8 text-right">
                    {String(pattern.hour).padStart(2, "0")}h
                  </span>
                  <div className="flex-1 h-5 rounded-md bg-accent/5 overflow-hidden relative">
                    <div
                      className="h-full rounded-md transition-all duration-700"
                      style={{
                        width: `${intensity * 100}%`,
                        backgroundColor: `oklch(${0.82 + intensity * 0.04} ${0.15 + intensity * 0.05} 118 / ${0.3 + intensity * 0.6})`,
                      }}
                    />
                    <span className="absolute inset-0 flex items-center px-2 text-[11px] font-medium text-foreground/70">
                      {pattern.avgFlow} — {pattern.sessions} sessões
                    </span>
                  </div>
                </div>
              );
            })}
          </div>

          <div className="mt-4 flex items-start gap-2 p-3 rounded-xl bg-accent/5 border border-accent/10">
            <Sparkles className="h-3.5 w-3.5 text-accent mt-0.5 shrink-0" />
            <p className="text-xs text-muted-foreground">
              <span className="text-accent font-medium">Insight:</span> Seu pico
              de flow é entre 08h e 10h. Agende tarefas de Deep Work nesse
              período para maximizar resultados.
            </p>
          </div>
        </motion.div>
      </div>

      {/* ⚡ Gatilhos + 🚧 Bloqueios */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Gatilhos de Flow */}
        <motion.div
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.3 }}
          className="rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-6 shadow-sm"
        >
          <div className="flex items-center gap-2 mb-5">
            <Zap className="h-4 w-4 text-accent" />
            <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/70">
              Gatilhos de Flow
            </span>
          </div>

          <div className="space-y-3">
            {mockFlowTriggers.map((trigger) => (
              <div
                key={trigger.id}
                className="flex items-center gap-4 p-3 rounded-xl border border-border/30 bg-white/50"
              >
                <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-accent/10">
                  <ArrowUp className="h-3.5 w-3.5 text-accent" />
                </div>
                <div className="flex-1">
                  <p className="text-sm font-medium text-foreground">
                    {trigger.label}
                  </p>
                  <p className="text-xs text-muted-foreground">
                    {trigger.count}x usado · média {trigger.avgScore}/100
                  </p>
                </div>
                <div className="text-right">
                  <span className="text-sm font-semibold text-accent">
                    +{trigger.avgScore - 50}%
                  </span>
                </div>
              </div>
            ))}
          </div>

          <div className="mt-4 flex items-center gap-2 p-3 rounded-xl bg-emerald-50 border border-emerald-200/50">
            <CheckCircle2 className="h-3.5 w-3.5 text-emerald-500 shrink-0" />
            <p className="text-xs text-emerald-700">
              Lo-Fi e Manhã cedo são seus maiores impulsionadores de flow
            </p>
          </div>
        </motion.div>

        {/* Bloqueios */}
        <motion.div
          initial={{ opacity: 0, y: 16 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, delay: 0.35 }}
          className="rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-6 shadow-sm"
        >
          <div className="flex items-center gap-2 mb-5">
            <AlertTriangle className="h-4 w-4 text-red-400" />
            <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/70">
              Bloqueios de Flow
            </span>
          </div>

          <div className="space-y-3">
            {mockFlowBlockers.map((blocker) => {
              const impactColor =
                blocker.impact === "high"
                  ? "text-red-500 bg-red-50"
                  : "text-yellow-500 bg-yellow-50";
              const barColor =
                blocker.impact === "high"
                  ? "bg-red-400"
                  : "bg-yellow-400";
              return (
                <div
                  key={blocker.id}
                  className="p-4 rounded-xl border border-border/30 bg-white/50"
                >
                  <div className="flex items-center justify-between mb-2">
                    <p className="text-sm font-medium text-foreground">
                      {blocker.label}
                    </p>
                    <span
                      className={`text-[10px] font-semibold px-1.5 py-0.5 rounded-full ${impactColor}`}
                    >
                      {blocker.impact === "high"
                        ? "Alto Impacto"
                        : "Médio Impacto"}
                    </span>
                  </div>
                  <div className="flex items-center gap-3">
                    <div className="flex-1 h-1.5 rounded-full bg-border/50 overflow-hidden">
                      <div
                        className={`h-full rounded-full ${barColor}`}
                        style={{
                          width: `${(blocker.frequency / 10) * 100}%`,
                        }}
                      />
                    </div>
                    <span className="text-xs font-medium text-muted-foreground">
                      {blocker.frequency}x/semana
                    </span>
                  </div>
                </div>
              );
            })}
          </div>

          <div className="mt-4 flex items-center gap-2 p-3 rounded-xl bg-red-50 border border-red-200/50">
            <AlertTriangle className="h-3.5 w-3.5 text-red-500 shrink-0" />
            <p className="text-xs text-red-700">
              Notificações do celular são seu maior bloqueio. Ative o Focus Mode
              antes das sessões.
            </p>
          </div>
        </motion.div>
      </div>

      {/* 🏆 Conquistas / Milestones */}
      <motion.div
        initial={{ opacity: 0, y: 16 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.4 }}
        className="rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-6 shadow-sm"
      >
        <div className="flex items-center gap-2 mb-5">
          <Target className="h-4 w-4 text-accent" />
          <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/70">
            Conquistas de Flow
          </span>
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-6 gap-4">
          {mockFlowMilestones.map((milestone) => (
            <div
              key={milestone.id}
              className={`relative p-4 rounded-xl border text-center transition-all ${
                milestone.achieved
                  ? "bg-accent/5 border-accent/20"
                  : "bg-white/50 border-border/30 opacity-60"
              }`}
            >
              {!milestone.achieved && (
                <div className="absolute top-2 right-2">
                  <Lock className="h-3 w-3 text-muted-foreground" />
                </div>
              )}
              <div
                className={`flex h-9 w-9 items-center justify-center rounded-full mx-auto mb-3 ${
                  milestone.achieved
                    ? "bg-accent/20 text-accent"
                    : "bg-border/40 text-muted-foreground"
                }`}
              >
                {milestone.achieved ? (
                  <CheckCircle2 className="h-4 w-4" />
                ) : (
                  <Lock className="h-3.5 w-3.5" />
                )}
              </div>
              <p className="text-xs font-semibold text-foreground leading-tight mb-1">
                {milestone.title}
              </p>
              <p className="text-[10px] text-muted-foreground leading-tight">
                {milestone.description}
              </p>
              {milestone.achieved && milestone.date && (
                <p className="text-[10px] text-accent mt-1.5 font-medium">
                  {new Date(milestone.date).toLocaleDateString("pt-BR")}
                </p>
              )}
            </div>
          ))}
        </div>
      </motion.div>
    </div>
  );
}