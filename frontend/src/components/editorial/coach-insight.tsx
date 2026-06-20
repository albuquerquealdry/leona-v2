"use client";

import { motion } from "framer-motion";
import { Sparkles } from "lucide-react";

interface CoachInsightProps {
  insight: string;
  children?: React.ReactNode;
}

export function CoachInsight({ insight, children }: CoachInsightProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
      transition={{ duration: 0.6, ease: "easeOut" }}
      className="relative"
    >
      <div className="absolute -left-4 top-0 bottom-0 w-1 bg-gradient-to-b from-accent/40 to-accent/10 rounded-full" />
      <div className="pl-6 space-y-4">
        <div className="flex items-center gap-2">
          <div className="flex h-6 w-6 items-center justify-center rounded-full bg-accent/10">
            <Sparkles className="h-3.5 w-3.5 text-accent" />
          </div>
          <p className="text-small">Coach Insight</p>
        </div>
        <p className="text-heading-lg text-foreground max-w-2xl leading-snug">
          {insight}
        </p>
        {children && (
          <div className="pt-2">
            {children}
          </div>
        )}
      </div>
    </motion.div>
  );
}