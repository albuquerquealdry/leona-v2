"use client";

import { motion } from "framer-motion";
import { BookOpen, Sparkles } from "lucide-react";

export default function ProgramsPage() {
  return (
    <div className="space-y-10">
      <motion.section
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, ease: "easeOut" }}
      >
        <div className="flex items-center gap-2 mb-3">
          <BookOpen className="h-4 w-4 text-accent" />
          <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/60">
            Programs
          </span>
        </div>
        <h1 className="text-display-lg md:text-heading-xl font-serif tracking-tight leading-[1.1]">
          Programas de{" "}
          <span className="text-accent italic">Desenvolvimento</span>
        </h1>
        <p className="text-body-lg text-muted-foreground max-w-[500px] mt-4">
          Programas guiados para desenvolver habilidades específicas com
          acompanhamento de progresso.
        </p>
      </motion.section>

      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
        {[
          {
            title: "Deep Work Intensivo",
            desc: "30 dias de foco profundo com sessões guiadas",
            duration: "30 dias",
            level: "Intermediário",
          },
          {
            title: "Fundamentos do Flow",
            desc: "Aprenda a identificar e induzir seu estado de flow",
            duration: "14 dias",
            level: "Iniciante",
          },
          {
            title: "Mestre da Consistência",
            desc: "Construa o hábito de sessões diárias de foco",
            duration: "21 dias",
            level: "Avançado",
          },
        ].map((program, i) => (
          <motion.div
            key={program.title}
            initial={{ opacity: 0, y: 16 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.4, delay: 0.1 * i }}
            className="rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-6 shadow-sm hover:shadow-md hover:border-accent/20 transition-all"
          >
            <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-accent/10 mb-4">
              <Sparkles className="h-4 w-4 text-accent" />
            </div>
            <h3 className="text-base font-semibold text-foreground mb-2">
              {program.title}
            </h3>
            <p className="text-sm text-muted-foreground mb-4">{program.desc}</p>
            <div className="flex items-center justify-between">
              <span className="text-xs text-muted-foreground">
                {program.duration}
              </span>
              <span className="text-[11px] font-medium text-accent bg-accent/10 px-2 py-0.5 rounded-full">
                {program.level}
              </span>
            </div>
          </motion.div>
        ))}
      </div>
    </div>
  );
}