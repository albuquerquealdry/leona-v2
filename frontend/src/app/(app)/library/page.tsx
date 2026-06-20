"use client";

import { motion } from "framer-motion";
import { Library, FileText, Video, Headphones, Bookmark } from "lucide-react";

const resources = [
  { icon: FileText, title: "Guia de Deep Work", type: "Artigo", readTime: "8 min" },
  { icon: Video, title: "Flow State Explained", type: "Vídeo", readTime: "12 min" },
  { icon: Headphones, title: "Lo-Fi Focus Beats", type: "Áudio", readTime: "60 min" },
  { icon: Bookmark, title: "WOOP Method Guide", type: "Guia", readTime: "5 min" },
];

export default function LibraryPage() {
  return (
    <div className="space-y-10">
      <motion.section
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, ease: "easeOut" }}
      >
        <div className="flex items-center gap-2 mb-3">
          <Library className="h-4 w-4 text-accent" />
          <span className="text-xs font-semibold uppercase tracking-wider text-muted-foreground/60">
            Library
          </span>
        </div>
        <h1 className="text-display-lg md:text-heading-xl font-serif tracking-tight leading-[1.1]">
          Biblioteca de{" "}
          <span className="text-accent italic">Recursos</span>
        </h1>
        <p className="text-body-lg text-muted-foreground max-w-[500px] mt-4">
          Artigos, vídeos e guias para aprofundar seu conhecimento sobre flow e produtividade.
        </p>
      </motion.section>

      <div className="grid grid-cols-1 sm:grid-cols-2 gap-6">
        {resources.map((item, i) => {
          const Icon = item.icon;
          return (
            <motion.div
              key={item.title}
              initial={{ opacity: 0, y: 16 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.4, delay: 0.1 * i }}
              className="flex items-center gap-4 rounded-2xl bg-white/70 backdrop-blur-sm border border-border/50 p-5 shadow-sm hover:shadow-md hover:border-accent/20 transition-all cursor-pointer"
            >
              <div className="flex h-12 w-12 items-center justify-center rounded-xl bg-accent/10 shrink-0">
                <Icon className="h-5 w-5 text-accent" />
              </div>
              <div className="flex-1 min-w-0">
                <h3 className="text-sm font-semibold text-foreground truncate">
                  {item.title}
                </h3>
                <p className="text-xs text-muted-foreground mt-0.5">
                  {item.type} · {item.readTime}
                </p>
              </div>
            </motion.div>
          );
        })}
      </div>
    </div>
  );
}