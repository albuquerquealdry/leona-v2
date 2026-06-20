"use client";

import { motion } from "framer-motion";

interface MetricHighlightProps {
  label: string;
  value: string;
  narrative: string;
  delay?: number;
}

export function MetricHighlight({ label, value, narrative, delay = 0 }: MetricHighlightProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
      transition={{ duration: 0.6, delay, ease: "easeOut" }}
      className="border-t border-border/40 pt-4 space-y-1"
    >
      <p className="text-small">{label}</p>
      <div className="flex items-baseline gap-2">
        <span className="text-heading-xl text-foreground">{value}</span>
      </div>
      <p className="text-body text-muted-foreground">{narrative}</p>
    </motion.div>
  );
}