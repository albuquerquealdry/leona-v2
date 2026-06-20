"use client";

import { motion } from "framer-motion";
import { Target, ArrowRight } from "lucide-react";

interface GoalCardProps {
  title: string;
  progress: number;
  wish: string;
  outcome: string;
  obstacle: string;
  plan: string;
}

export function GoalCard({
  title,
  progress,
  wish,
  outcome,
  obstacle,
  plan,
}: GoalCardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 16 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5, ease: "easeOut", delay: 0.15 }}
      className="rounded-2xl dark-card p-6 relative overflow-hidden"
    >
      <div className="absolute -top-20 -left-20 w-40 h-40 bg-accent/5 blur-3xl rounded-full" />

      <div className="relative z-10">
        <div className="flex items-center gap-2 mb-4">
          <Target className="h-4 w-4 text-accent" />
          <span className="text-xs font-semibold uppercase tracking-wider text-accent/70">
            Objetivo Principal
          </span>
        </div>

        <h3 className="text-lg font-semibold text-white mb-4">{title}</h3>

        {/* Progress bar */}
        <div className="mb-5">
          <div className="flex items-center justify-between mb-2">
            <span className="text-xs text-white/40">Progresso</span>
            <span className="text-xs font-medium text-accent">{progress}%</span>
          </div>
          <div className="h-2 rounded-full bg-white/10 overflow-hidden">
            <motion.div
              initial={{ width: 0 }}
              animate={{ width: `${progress}%` }}
              transition={{ duration: 1, delay: 0.5, ease: "easeOut" }}
              className="h-full rounded-full bg-gradient-to-r from-accent/60 to-accent"
            />
          </div>
        </div>

        {/* WOOP */}
        <div className="space-y-2.5 text-sm">
          <div className="flex items-start gap-2.5">
            <span className="text-[10px] font-semibold uppercase tracking-widest text-accent/50 mt-0.5 w-16 shrink-0">
              Wish
            </span>
            <span className="text-white/70">{wish}</span>
          </div>
          <div className="flex items-start gap-2.5">
            <span className="text-[10px] font-semibold uppercase tracking-widest text-accent/50 mt-0.5 w-16 shrink-0">
              Outcome
            </span>
            <span className="text-white/70">{outcome}</span>
          </div>
          <div className="flex items-start gap-2.5">
            <span className="text-[10px] font-semibold uppercase tracking-widest text-accent/50 mt-0.5 w-16 shrink-0">
              Obstacle
            </span>
            <span className="text-white/70">{obstacle}</span>
          </div>
          <div className="flex items-start gap-2.5">
            <span className="text-[10px] font-semibold uppercase tracking-widest text-accent/50 mt-0.5 w-16 shrink-0">
              Plan
            </span>
            <span className="text-white/70">{plan}</span>
          </div>
        </div>

        <button className="mt-5 flex items-center gap-1.5 text-xs font-medium text-accent hover:text-accent/80 transition-colors">
          Ver detalhes
          <ArrowRight className="h-3 w-3" />
        </button>
      </div>
    </motion.div>
  );
}