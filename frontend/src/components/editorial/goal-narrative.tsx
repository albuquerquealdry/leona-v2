"use client";

import { motion } from "framer-motion";

interface GoalNarrativeProps {
  title: string;
  progress: number;
  wish: string;
  outcome: string;
  obstacle: string;
  plan: string;
}

export function GoalNarrative({ title, progress, wish, outcome, obstacle, plan }: GoalNarrativeProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
      transition={{ duration: 0.6, ease: "easeOut" }}
      className="space-y-6"
    >
      <p className="text-small inline-flex items-center gap-2">
        <span className="h-1.5 w-1.5 rounded-full bg-accent" />
        Objetivo Principal
      </p>

      <h2 className="text-heading-xl text-foreground max-w-2xl gradient-text">
        {title}
      </h2>

      {/* Progress bar - warm */}
      <div className="max-w-md">
        <div className="flex items-baseline justify-between mb-3">
          <span className="text-body text-muted-foreground">Progresso</span>
          <span className="text-heading-lg text-foreground">{progress}%</span>
        </div>
        <div className="h-2 w-full rounded-full bg-accent/10 overflow-hidden">
          <motion.div
            initial={{ width: 0 }}
            whileInView={{ width: `${progress}%` }}
            viewport={{ once: true }}
            transition={{ duration: 1.2, delay: 0.3, ease: "easeOut" }}
            className="h-full rounded-full bg-gradient-to-r from-accent to-violet-400"
          />
        </div>
      </div>

      {/* WOOP narrative */}
      <div className="grid grid-cols-2 gap-x-12 gap-y-6 max-w-xl">
        <div className="space-y-1.5">
          <p className="text-small">Wish</p>
          <p className="text-body text-foreground">{wish}</p>
        </div>
        <div className="space-y-1.5">
          <p className="text-small">Outcome</p>
          <p className="text-body text-foreground">{outcome}</p>
        </div>
        <div className="space-y-1.5">
          <p className="text-small">Obstacle</p>
          <p className="text-body text-foreground">{obstacle}</p>
        </div>
        <div className="space-y-1.5">
          <p className="text-small">Plan</p>
          <p className="text-body text-foreground">{plan}</p>
        </div>
      </div>
    </motion.div>
  );
}