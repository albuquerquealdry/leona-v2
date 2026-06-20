"use client";

import { motion } from "framer-motion";
import { TrendingUp, TrendingDown, Minus } from "lucide-react";
import { cn } from "@/lib/utils";
import type { TrendDirection } from "@/lib/mock/data";

interface MetricCardProps {
  label: string;
  value: number;
  max?: number;
  unit?: string;
  trend?: TrendDirection;
  trendValue?: string;
  index?: number;
}

export function MetricCard({
  label,
  value,
  max = 100,
  unit,
  trend,
  trendValue,
  index = 0,
}: MetricCardProps) {
  const percentage = (value / max) * 100;

  return (
    <motion.div
      initial={{ opacity: 0, y: 16 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.4, delay: index * 0.08, ease: "easeOut" }}
      className="relative overflow-hidden rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-5 shadow-sm hover:shadow-md hover:border-accent/20 transition-all duration-300 group"
    >
      {/* Mini sparkline bar */}
      <div className="absolute bottom-0 left-0 right-0 h-1 bg-accent/10">
        <div
          className="h-full bg-gradient-to-r from-accent/40 to-accent rounded-r-full transition-all duration-700"
          style={{ width: `${percentage}%` }}
        />
      </div>

      <div className="flex items-start justify-between mb-3">
        <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/70">
          {label}
        </span>
        {trend && (
          <span
            className={cn(
              "flex items-center gap-0.5 text-[11px] font-medium rounded-full px-1.5 py-0.5",
              trend === "up" && "text-emerald-600 bg-emerald-50",
              trend === "down" && "text-red-500 bg-red-50",
              trend === "stable" && "text-muted-foreground bg-muted/50"
            )}
          >
            {trend === "up" && <TrendingUp className="h-3 w-3" />}
            {trend === "down" && <TrendingDown className="h-3 w-3" />}
            {trend === "stable" && <Minus className="h-3 w-3" />}
            {trendValue}
          </span>
        )}
      </div>

      <div className="flex items-baseline gap-1">
        <span className="text-3xl font-semibold tracking-tight text-foreground">
          {value}
        </span>
        {unit && (
          <span className="text-sm font-medium text-muted-foreground">
            {unit}
          </span>
        )}
      </div>
    </motion.div>
  );
}