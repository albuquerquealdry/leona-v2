"use client";

import { motion } from "framer-motion";
import { Settings, Bell, Shield, Palette, Clock, User } from "lucide-react";

const settingsGroups = [
  {
    icon: User,
    title: "Perfil",
    items: ["Nome", "Email", "Fuso Horário"],
  },
  {
    icon: Bell,
    title: "Notificações",
    items: ["Lembretes diários", "Resumo semanal", "Alertas de Flow"],
  },
  {
    icon: Clock,
    title: "Sessões",
    items: ["Duração padrão: 45min", "Pausa: 15min", "Sessões por dia: 4"],
  },
  {
    icon: Palette,
    title: "Aparência",
    items: ["Tema: Claro", "Fonte: Inter", "Modo: Padrão"],
  },
  {
    icon: Shield,
    title: "Privacidade",
    items: ["Dados anônimos", "Exportar dados", "Deletar conta"],
  },
];

export default function SettingsPage() {
  return (
    <div className="space-y-10">
      <motion.section
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, ease: "easeOut" }}
      >
        <div className="flex items-center gap-2 mb-3">
          <Settings className="h-4 w-4 text-accent" />
          <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/60">
            Settings
          </span>
        </div>
        <h1 className="text-display-lg md:text-heading-xl font-serif tracking-tight leading-[1.1]">
          Configurações do{" "}
          <span className="text-accent italic">Cortex</span>
        </h1>
        <p className="text-body-lg text-muted-foreground max-w-[500px] mt-4">
          Personalize sua experiência no Cortex.
        </p>
      </motion.section>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        {settingsGroups.map((group, i) => {
          const Icon = group.icon;
          return (
            <motion.div
              key={group.title}
              initial={{ opacity: 0, y: 16 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.4, delay: 0.1 * i }}
              className="rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-6 shadow-sm"
            >
              <div className="flex items-center gap-3 mb-4">
                <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-accent/10">
                  <Icon className="h-4 w-4 text-accent" />
                </div>
                <span className="text-sm font-semibold text-foreground">
                  {group.title}
                </span>
              </div>
              <div className="space-y-2">
                {group.items.map((item) => (
                  <div
                    key={item}
                    className="flex items-center justify-between p-2.5 rounded-lg hover:bg-accent/5 transition-colors"
                  >
                    <span className="text-sm text-muted-foreground">
                      {item}
                    </span>
                    <button className="text-xs font-medium text-accent hover:text-accent/80">
                      Editar
                    </button>
                  </div>
                ))}
              </div>
            </motion.div>
          );
        })}
      </div>
    </div>
  );
}