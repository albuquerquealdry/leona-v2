"use client";

import { motion } from "framer-motion";
import { Quote, Sparkles } from "lucide-react";

interface CoachInsightCardProps {
  insight: string;
  avatar: string;
  name: string;
  role: string;
}

export function CoachInsightCard({
  insight,
  avatar,
  name,
  role,
}: CoachInsightCardProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 16 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5, ease: "easeOut", delay: 0.2 }}
      className="rounded-2xl dark-card p-6 relative overflow-hidden"
    >
      {/* Background glow */}
      <div className="absolute -top-20 -right-20 w-40 h-40 bg-accent/5 blur-3xl rounded-full" />

      <div className="relative z-10">
        <div className="flex items-center gap-3 mb-4">
          <div className="flex h-10 w-10 items-center justify-center rounded-full bg-gradient-to-br from-accent to-lime-600 text-sm font-semibold text-white shadow-lg ring-2 ring-accent/30">
            {avatar}
          </div>
          <div>
            <p className="text-sm font-medium text-white">{name}</p>
            <p className="text-[11px] text-accent/80">{role}</p>
          </div>
          <Sparkles className="ml-auto h-4 w-4 text-accent/60" />
        </div>

        <div className="relative">
          <Quote className="h-5 w-5 text-accent/40 mb-2" />
          <p className="text-sm text-white/80 leading-relaxed">{insight}</p>
        </div>
      </div>
    </motion.div>
  );
}