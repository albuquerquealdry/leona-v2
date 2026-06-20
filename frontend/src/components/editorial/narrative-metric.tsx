"use client";

import { motion } from "framer-motion";

interface NarrativeMetricProps {
  label: string;
  value: string | number;
  narrative: string;
  className?: string;
  accent?: boolean;
}

export function NarrativeMetric({ label, value, narrative, className = "", accent = false }: NarrativeMetricProps) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true }}
      transition={{ duration: 0.6, ease: "easeOut" }}
      className={`space-y-3 ${className}`}
    >
      <p className="text-small">{label}</p>
      <p className={`text-display-lg ${accent ? "flow-glow gradient-text-warm" : "text-foreground"}`}>
        {value}
      </p>
      <p className="text-body text-muted-foreground max-w-md leading-relaxed">
        {narrative}
      </p>
    </motion.div>
  );
}