"use client";

import {
  mockUser,
  mockMetrics,
  mockGoals,
  mockInsights,
  mockFlowWeek,
  mockStreak,
  mockNextAction,
  mockCoachInsight,
  mockBehaviorSignals,
} from "@/lib/mock/data";
import { HeroSection } from "@/components/editorial/hero-section";
import { MetricCard } from "@/components/editorial/metric-card";
import { FlowGauge } from "@/components/editorial/flow-gauge";
import { GoalCard } from "@/components/editorial/goal-card";
import { CoachInsightCard } from "@/components/editorial/coach-insight-card";
import { NextActionCard } from "@/components/editorial/next-action-card";
import { StreakCard } from "@/components/editorial/streak-card";
import { FlowTimeline } from "@/components/editorial/flow-timeline";
import { motion } from "framer-motion";
import { Brain, TrendingUp, Target, BarChart3 } from "lucide-react";

export default function DashboardPage() {
  const hour = new Date().getHours();
  const greeting =
    hour < 12 ? "Bom dia" : hour < 18 ? "Boa tarde" : "Boa noite";

  // Top 4 metrics for the hero grid
  const topMetrics = mockMetrics.slice(0, 4);
  const flowMetric = mockMetrics[0];
  const mainGoal = mockGoals[0];

  return (
    <div className="space-y-10">
      {/* 🎯 Hero Section */}
      <HeroSection
        greeting={greeting}
        name={mockUser.name}
        narrative="Seu nível de clareza está acima da média hoje. As últimas três sessões indicam uma forte tendência de Flow. A melhor oportunidade do dia está entre 08:00 e 10:00."
      >
        {topMetrics.map((metric, i) => (
          <MetricCard
            key={metric.label}
            label={metric.label}
            value={metric.value}
            max={metric.max}
            unit={metric.unit}
            trend={metric.trend}
            trendValue={metric.trendValue}
            index={i}
          />
        ))}
      </HeroSection>

      {/* 📊 Main Grid: Content + Right Sidebar */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Left — 2 columns */}
        <div className="lg:col-span-2 space-y-6">
          {/* Row: Goal + Next Action */}
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
            <GoalCard
              title={mainGoal.title}
              progress={mainGoal.progress}
              wish={mainGoal.wish}
              outcome={mainGoal.outcome}
              obstacle={mainGoal.obstacle}
              plan={mainGoal.plan}
            />
            <NextActionCard action={mockNextAction} />
          </div>

          {/* Flow Timeline */}
          <motion.div
            initial={{ opacity: 0, y: 16 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, ease: "easeOut", delay: 0.25 }}
            className="rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-6 shadow-sm"
          >
            <div className="flex items-center gap-2 mb-6">
              <TrendingUp className="h-4 w-4 text-accent" />
              <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/70">
                Evolução do Flow
              </span>
            </div>
            <FlowTimeline data={mockFlowWeek} />
          </motion.div>

          {/* Behavioral Insights */}
          <motion.div
            initial={{ opacity: 0, y: 16 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, ease: "easeOut", delay: 0.4 }}
            className="rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-6 shadow-sm"
          >
            <div className="flex items-center gap-2 mb-5">
              <Brain className="h-4 w-4 text-accent" />
              <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/70">
                Insights Comportamentais
              </span>
            </div>
            <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
              {mockBehaviorSignals.filter(s => s.active).map((signal, i) => (
                <div
                  key={signal.type}
                  className="flex flex-col items-center gap-1.5 p-3 rounded-xl bg-accent/5 border border-accent/10"
                >
                  <span className="text-xl font-bold text-accent">
                    {signal.value}
                  </span>
                  <span className="text-[11px] font-medium text-muted-foreground text-center">
                    {signal.label}
                  </span>
                </div>
              ))}
            </div>
          </motion.div>
        </div>

        {/* Right — 1 column */}
        <div className="space-y-6">
          <FlowGauge value={flowMetric.value} />

          <CoachInsightCard
            insight={mockCoachInsight.insight}
            avatar={mockCoachInsight.avatar}
            name={mockCoachInsight.name}
            role={mockCoachInsight.role}
          />

          <StreakCard data={mockStreak} />
        </div>
      </div>

      {/* 📌 Quick Insights Footer */}
      <motion.section
        initial={{ opacity: 0, y: 16 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, ease: "easeOut", delay: 0.45 }}
        className="rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-6 shadow-sm"
      >
        <div className="flex items-center gap-2 mb-5">
          <BarChart3 className="h-4 w-4 text-accent" />
          <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/70">
            Métricas Rápidas
          </span>
        </div>
        <div className="grid grid-cols-2 sm:grid-cols-4 gap-4">
          {mockInsights.map((insight) => (
            <div
              key={insight.id}
              className="p-4 rounded-xl border border-border/40 bg-white/50"
            >
              <p className="text-[11px] font-semibold uppercase tracking-wider text-muted-foreground/60 mb-1">
                {insight.title}
              </p>
              <p className="text-lg font-semibold text-foreground">
                {insight.value}
              </p>
              <p className="text-xs text-muted-foreground mt-0.5">
                {insight.description}
              </p>
            </div>
          ))}
        </div>
      </motion.section>
    </div>
  );
}