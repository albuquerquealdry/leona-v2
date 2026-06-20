"use client";

import { mockUser, mockGoals, mockBehaviorSignals } from "@/lib/mock/data";
import { PageHeader } from "@/components/editorial/page-header";
import { EditorialSection } from "@/components/editorial/editorial-section";
import { motion } from "framer-motion";

export default function ProfilePage() {
  const profileItems = [
    { label: "Ocupação", value: mockUser.occupation },
    { label: "Faixa Etária", value: mockUser.ageRange },
    { label: "Nível de Experiência", value: mockUser.experienceLevel },
    { label: "Fuso Horário", value: mockUser.timezone },
  ];

  const preferenceItems = [
    { label: "Estilo de Coaching", value: mockUser.coachingStyle },
    { label: "Frequência de Notificações", value: mockUser.notificationFrequency },
    { label: "Horário de Trabalho", value: mockUser.workSchedule },
    { label: "Duração de Foco Preferida", value: `${mockUser.preferredFocusDuration} min` },
  ];

  return (
    <div className="space-y-8">
      <PageHeader
        title="Perfil"
        subtitle="Identidade, preferências e perfil cognitivo"
      />

      {/* Identity */}
      <EditorialSection>
        <p className="text-small mb-6">Identidade</p>
        <div className="flex items-center gap-5">
          <div className="flex h-14 w-14 items-center justify-center rounded-full bg-foreground/10 text-lg font-medium text-foreground">
            {mockUser.name.charAt(0)}
          </div>
          <div>
            <p className="text-heading-lg text-foreground">{mockUser.name}</p>
            <p className="text-body text-muted-foreground">{mockUser.email}</p>
          </div>
        </div>
      </EditorialSection>

      <div className="editorial-divider" />

      {/* Info Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 gap-12">
        <EditorialSection>
          <p className="text-small mb-6">Informações Pessoais</p>
          <div className="space-y-5">
            {profileItems.map((item) => (
              <div key={item.label} className="border-t border-border/40 pt-3 flex justify-between items-baseline">
                <span className="text-caption">{item.label}</span>
                <span className="text-body text-foreground capitalize">{item.value}</span>
              </div>
            ))}
          </div>
        </EditorialSection>

        <EditorialSection delay={0.1}>
          <p className="text-small mb-6">Preferências</p>
          <div className="space-y-5">
            {preferenceItems.map((item) => (
              <div key={item.label} className="border-t border-border/40 pt-3 flex justify-between items-baseline">
                <span className="text-caption">{item.label}</span>
                <span className="text-body text-foreground capitalize">{item.value}</span>
              </div>
            ))}
          </div>
        </EditorialSection>
      </div>

      <div className="editorial-divider" />

      {/* Cognitive & Behavior Profile */}
      <EditorialSection>
        <p className="text-small mb-6">Perfil Comportamental</p>
        <div className="flex flex-wrap gap-3">
          {mockBehaviorSignals.map((signal) => (
            <span
              key={signal.type}
              className={`px-4 py-2 text-sm ${
                signal.active
                  ? "bg-foreground/5 text-foreground border border-border/60"
                  : "text-muted-foreground border border-border/20"
              }`}
            >
              {signal.label}
            </span>
          ))}
        </div>
      </EditorialSection>

      <div className="editorial-divider" />

      {/* Active Goals */}
      <EditorialSection>
        <p className="text-small mb-6">Objetivos Ativos ({mockGoals.length})</p>
        <div className="space-y-5">
          {mockGoals.map((goal) => (
            <div key={goal.id} className="border-t border-border/40 pt-4 flex items-center justify-between">
              <p className="text-body text-foreground">{goal.title}</p>
              <span className="text-heading text-foreground">{goal.progress}%</span>
            </div>
          ))}
        </div>
      </EditorialSection>
    </div>
  );
}