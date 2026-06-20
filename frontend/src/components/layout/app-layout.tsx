"use client";

import { Sidebar } from "@/components/layout/sidebar";
import { Bell, Calendar } from "lucide-react";

export function AppLayout({ children }: { children: React.ReactNode }) {
  const today = new Date();
  const dateStr = today.toLocaleDateString("pt-BR", {
    day: "numeric",
    month: "long",
    year: "numeric",
  });

  return (
    <div className="flex h-screen overflow-hidden bg-background">
      <Sidebar />
      <div className="flex-1 flex flex-col overflow-hidden">
        {/* Topbar */}
        <header className="flex items-center justify-between px-8 py-3 border-b border-border/30 bg-background/70 backdrop-blur-md">
          <div className="flex items-center gap-2 text-sm text-muted-foreground">
            <Calendar className="h-4 w-4" />
            <span className="font-medium capitalize">{dateStr}</span>
          </div>
          <button className="relative flex h-9 w-9 items-center justify-center rounded-xl hover:bg-accent/10 transition-colors">
            <Bell className="h-4 w-4 text-muted-foreground" />
            <span className="absolute top-2 right-2 h-2 w-2 rounded-full bg-accent ring-2 ring-background" />
          </button>
        </header>

        {/* Main content */}
        <main className="flex-1 overflow-y-auto relative">
          {/* Warm ambient glow backgrounds */}
          <div className="fixed inset-0 pointer-events-none overflow-hidden">
            <div className="absolute -top-40 -left-40 w-[600px] h-[600px] warm-glow rounded-full opacity-60" />
            <div className="absolute top-1/3 -right-32 w-[500px] h-[500px] warm-glow-amber rounded-full opacity-40" />
            <div className="absolute bottom-0 left-1/4 w-[400px] h-[400px] warm-glow-violet rounded-full opacity-30" />
          </div>
          <div className="relative z-10 mx-auto max-w-[1280px] px-8 py-8 md:px-12 md:py-10 lg:px-16">
            {children}
          </div>
        </main>
      </div>
    </div>
  );
}