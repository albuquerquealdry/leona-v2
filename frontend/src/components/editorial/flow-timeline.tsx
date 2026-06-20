"use client";

import { motion } from "framer-motion";

interface FlowTimelineProps {
  data: { day: string; flow: number }[];
}

export function FlowTimeline({ data }: FlowTimelineProps) {
  const maxFlow = Math.max(...data.map((d) => d.flow));

  return (
    <motion.div
      initial={{ opacity: 0 }}
      whileInView={{ opacity: 1 }}
      viewport={{ once: true }}
      transition={{ duration: 0.6, ease: "easeOut" }}
      className="space-y-6"
    >
      <p className="text-small">Flow Timeline</p>

      <div className="flex items-end gap-4 max-w-xl">
        {data.map((point, i) => {
          const height = Math.max((point.flow / maxFlow) * 140, 12);
          const isHighest = point.flow === maxFlow;
          return (
            <div key={point.day} className="flex-1 flex flex-col items-center gap-3">
              <motion.span
                initial={{ opacity: 0, y: -5 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: 0.3 + i * 0.08 }}
                className={`text-caption tabular-nums font-medium ${isHighest ? "gradient-text-warm" : "text-foreground"}`}
              >
                {point.flow}
              </motion.span>
              <motion.div
                initial={{ height: 0 }}
                whileInView={{ height }}
                viewport={{ once: true }}
                transition={{ duration: 0.7, delay: i * 0.1, ease: "easeOut" }}
                className={`w-full rounded-t-md ${
                  isHighest
                    ? "bg-gradient-to-t from-accent to-violet-300"
                    : "bg-gradient-to-t from-accent/30 to-accent/10"
                }`}
                style={{ minHeight: 8 }}
              />
              <span className="text-small text-muted-foreground">{point.day}</span>
            </div>
          );
        })}
      </div>
    </motion.div>
  );
}