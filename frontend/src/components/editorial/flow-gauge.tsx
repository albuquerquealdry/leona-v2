"use client";

import { motion } from "framer-motion";

interface FlowGaugeProps {
  value: number;
  max?: number;
  label?: string;
}

export function FlowGauge({ value, max = 100, label = "Current Flow" }: FlowGaugeProps) {
  const percentage = value / max;
  const circumference = 2 * Math.PI * 54;
  const offset = circumference * (1 - percentage);

  return (
    <motion.div
      initial={{ opacity: 0, scale: 0.9 }}
      animate={{ opacity: 1, scale: 1 }}
      transition={{ duration: 0.5, ease: "easeOut" }}
      className="rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-6 shadow-sm"
    >
      <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/70">
        {label}
      </span>
      <div className="flex flex-col items-center mt-4">
        <div className="relative w-[130px] h-[130px]">
          <svg className="w-full h-full -rotate-90" viewBox="0 0 120 120">
            {/* Track */}
            <circle
              cx="60"
              cy="60"
              r="54"
              className="gauge-track"
              strokeWidth="5"
            />
            {/* Fill */}
            <circle
              cx="60"
              cy="60"
              r="54"
              className="gauge-fill"
              strokeWidth="5"
              strokeDasharray={circumference}
              strokeDashoffset={offset}
              style={{ transition: "stroke-dashoffset 1s ease-out" }}
            />
          </svg>
          <div className="absolute inset-0 flex items-center justify-center">
            <div className="text-center">
              <span className="text-3xl font-bold tracking-tight text-foreground lime-glow">
                {value}
              </span>
              <span className="text-xs text-muted-foreground block -mt-0.5">
                / {max}
              </span>
            </div>
          </div>
        </div>
        <div className="flex items-center gap-2 mt-3">
          <div className="flex gap-1">
            {[1, 2, 3, 4, 5].map((star) => (
              <span
                key={star}
                className={`text-xs ${star <= Math.round(value / 20) ? "text-accent" : "text-border"}`}
              >
                ★
              </span>
            ))}
          </div>
        </div>
      </div>
    </motion.div>
  );
}