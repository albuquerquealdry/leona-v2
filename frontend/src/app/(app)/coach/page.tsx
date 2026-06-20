"use client";

import { mockUser, mockGoals } from "@/lib/mock/data";
import { PageHeader } from "@/components/editorial/page-header";
import { EditorialSection } from "@/components/editorial/editorial-section";
import { motion } from "framer-motion";

export default function CoachPage() {
  const mainGoal = mockGoals[0];

  const messages = [
    {
      content: `Você está próximo de concluir seu objetivo principal: ${mainGoal.title}.`,
      detail: `${mainGoal.progress}% concluído. O principal risco identificado é queda de consistência durante o período da tarde.`,
    },
    {
      content: "Sua energia média aumentou 12% esta semana.",
      detail: "Três sessões de Deep Work concluídas ontem. A consistência está criando momentum.",
    },
    {
      content: "Melhor horário para foco profundo: 08:00 - 11:00.",
      detail: "Seu pico de Flow ocorre neste período. Considere agendar sua próxima sessão para amanhã às 08:00.",
    },
    {
      content: "A interrupção mais frequente continua sendo Redes Sociais.",
      detail: "38% das interrupções registradas. Uma pausa digital programada pode aumentar seu foco em até 40%.",
    },
  ];

  return (
    <div className="space-y-8">
      <PageHeader
        title="Coach"
        subtitle="Cortex — Seu sistema de inteligência pessoal"
      />

      {messages.map((msg, i) => (
        <div key={i}>
          {i > 0 && <div className="editorial-divider" />}
          <EditorialSection delay={i * 0.15}>
            <motion.div
              initial={{ opacity: 0, x: -10 }}
              whileInView={{ opacity: 1, x: 0 }}
              viewport={{ once: true }}
              transition={{ duration: 0.5, delay: i * 0.15 + 0.2, ease: "easeOut" }}
              className="space-y-4"
            >
              <p className="text-heading-lg text-foreground max-w-2xl leading-snug">
                {msg.content}
              </p>
              <p className="text-body text-muted-foreground max-w-xl">
                {msg.detail}
              </p>
            </motion.div>
          </EditorialSection>
        </div>
      ))}

      <div className="editorial-divider" />

      <EditorialSection>
        <div className="space-y-4">
          <p className="text-small">Próximo Passo</p>
          <p className="text-heading-lg text-foreground max-w-2xl">
            Que tal iniciar uma sessão de Deep Work agora? Sua probabilidade de Flow está em 82%.
          </p>
          <motion.button
            whileHover={{ scale: 1.02 }}
            whileTap={{ scale: 0.98 }}
            className="mt-4 px-6 py-3 bg-foreground text-background text-sm font-medium rounded-sm transition-colors hover:opacity-90"
          >
            Iniciar Sessão de 45 min
          </motion.button>
        </div>
      </EditorialSection>
    </div>
  );
}