"use client";

import { motion } from "framer-motion";
import { Flame } from "lucide-react";
import type { StreakData } from "@/lib/mock/data";

interface StreakCardProps {
  data: StreakData;
}

export function StreakCard({ data }: StreakCardProps) {
  const grid = data.weeklyGrid.slice(0, 30);

  return (
    <motion.div
      initial={{ opacity: 0, y: 16 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5, ease: "easeOut", delay: 0.35 }}
      className="rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-6 shadow-sm"
    >
      <div className="flex items-center gap-2 mb-4">
        <Flame className="h-4 w-4 text-orange-500" />
        <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/70">
          Streak
        </span>
      </div>

      <div className="flex items-baseline gap-1 mb-1">
        <span className="text-3xl font-bold tracking-tight text-foreground">
          {data.currentStreak}
        </span>
        <span className="text-sm text-muted-foreground">dias</span>
      </div>

      <p className="text-xs text-muted-foreground mb-5">
        Melhor streak: {data.bestStreak} dias
      </p>

      {/* Monthly grid */}
      <div className="grid grid-cols-10 gap-1.5">
        {grid.map((active, i) => (
          <div
            key={i}
            className={`aspect-square rounded-md transition-colors ${
              active
                ? "bg-accent/70 shadow-sm"
                : "bg-border/30"
            }`}
          />
        ))}
      </div>
    </motion.div>
  );
}