"use client";

import { motion } from "framer-motion";

interface EditorialSectionProps {
  children: React.ReactNode;
  className?: string;
  delay?: number;
}

export function EditorialSection({ children, className = "", delay = 0 }: EditorialSectionProps) {
  return (
    <motion.section
      initial={{ opacity: 0, y: 16 }}
      whileInView={{ opacity: 1, y: 0 }}
      viewport={{ once: true, margin: "-100px" }}
      transition={{ duration: 0.6, delay, ease: "easeOut" }}
      className={`py-16 md:py-20 ${className}`}
    >
      {children}
    </motion.section>
  );
}