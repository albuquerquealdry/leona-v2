"use client";

import { motion } from "framer-motion";
import { Sparkles } from "lucide-react";

interface HeroSectionProps {
  greeting: string;
  name: string;
  narrative?: string;
  children?: React.ReactNode;
}

export function HeroSection({
  greeting,
  name,
  narrative,
  children,
}: HeroSectionProps) {
  return (
    <section className="relative overflow-hidden">
      <div className="relative z-10">
        <motion.p
          initial={{ opacity: 0, y: 10 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5, ease: "easeOut" }}
          className="text-sm font-medium text-muted-foreground flex items-center gap-2 mb-2"
        >
          <Sparkles className="h-3.5 w-3.5 text-accent" />
          {greeting}, {name}
        </motion.p>

        <motion.h1
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6, ease: "easeOut", delay: 0.1 }}
          className="text-display-lg md:text-display-xl font-serif tracking-tight leading-[1.05] max-w-[900px]"
        >
          Seu melhor dia começa com{" "}
          <span className="text-accent italic">clareza</span>
        </motion.h1>

        {narrative && (
          <motion.p
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, ease: "easeOut", delay: 0.25 }}
            className="text-body-lg text-muted-foreground max-w-[600px] mt-6 leading-relaxed"
          >
            {narrative}
          </motion.p>
        )}
      </div>

      {/* Molecular / neuron illustration accent */}
      <div className="absolute top-0 right-0 w-[280px] h-[280px] pointer-events-none opacity-[0.12]">
        <svg viewBox="0 0 200 200" fill="none" xmlns="http://www.w3.org/2000/svg">
          <circle cx="100" cy="100" r="3" fill="oklch(0.86 0.19 118)" />
          <circle cx="140" cy="60" r="2" fill="oklch(0.86 0.19 118)" />
          <circle cx="60" cy="50" r="2.5" fill="oklch(0.86 0.19 118)" />
          <circle cx="160" cy="120" r="2" fill="oklch(0.86 0.19 118)" />
          <circle cx="40" cy="140" r="2" fill="oklch(0.86 0.19 118)" />
          <circle cx="120" cy="160" r="2.5" fill="oklch(0.86 0.19 118)" />
          <circle cx="80" cy="30" r="1.5" fill="oklch(0.86 0.19 118)" />
          <circle cx="170" cy="80" r="1.5" fill="oklch(0.86 0.19 118)" />
          <circle cx="30" cy="100" r="2" fill="oklch(0.86 0.19 118)" />
          <path d="M100 100 L140 60 M100 100 L60 50 M100 100 L160 120 M100 100 L40 140 M100 100 L120 160 M100 100 L80 30 M100 100 L170 80 M100 100 L30 100" stroke="oklch(0.86 0.19 118)" strokeWidth="0.5" opacity="0.5" />
        </svg>
      </div>

      {children && (
        <div className="mt-8 grid grid-cols-2 sm:grid-cols-4 gap-4">
          {children}
        </div>
      )}
    </section>
  );
}