"use client";

import { motion } from "framer-motion";
import { Play, Clock } from "lucide-react";
import type { NextAction } from "@/lib/mock/data";

interface NextActionCardProps {
  action: NextAction;
}

export function NextActionCard({ action }: NextActionCardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 16 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5, ease: "easeOut", delay: 0.3 }}
      className="rounded-2xl dark-card p-6 relative overflow-hidden"
    >
      <div className="absolute -top-20 -right-20 w-40 h-40 bg-accent/5 blur-3xl rounded-full" />

      <div className="relative z-10">
        <span className="text-xs font-semibold uppercase tracking-wider text-accent/70">
          Próxima Ação
        </span>

        <div className="mt-3 mb-4">
          <h3 className="text-base font-semibold text-white mb-1.5">
            {action.title}
          </h3>
          <p className="text-sm text-white/60 leading-relaxed">
            {action.description}
          </p>
        </div>

        <div className="flex items-center justify-between">
          <div className="flex items-center gap-1.5 text-sm text-white/50">
            <Clock className="h-3.5 w-3.5" />
            <span>{action.duration}</span>
          </div>
          <button className="flex items-center gap-1.5 px-4 py-2 rounded-xl bg-accent text-accent-foreground text-xs font-semibold hover:bg-accent/90 transition-colors shadow-lg shadow-accent/20">
            <Play className="h-3.5 w-3.5" />
            Iniciar
          </button>
        </div>
      </div>
    </motion.div>
  );
}