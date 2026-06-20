"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { cn } from "@/lib/utils";
import { motion } from "framer-motion";
import {
  LayoutDashboard,
  Target,
  Brain,
  LineChart,
  Activity,
  BookOpen,
  Library,
  User,
  Settings,
  Zap,
} from "lucide-react";

const navItems = [
  { href: "/dashboard", label: "Dashboard", icon: LayoutDashboard },
  { href: "/goals", label: "Goals", icon: Target },
  { href: "/coach", label: "Coach", icon: Brain },
  { href: "/insights", label: "Insights", icon: LineChart },
  { href: "/flow", label: "Flow", icon: Activity },
  { href: "/programs", label: "Programs", icon: BookOpen },
  { href: "/library", label: "Library", icon: Library },
];

const bottomItems = [
  { href: "/profile", label: "Profile", icon: User },
  { href: "/settings", label: "Settings", icon: Settings },
];

export function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="flex h-screen w-60 flex-col border-r border-border/40 bg-sidebar/80 backdrop-blur-xl">
      {/* Logo */}
      <div className="flex h-16 items-center px-6">
        <Link
          href="/dashboard"
          className="flex items-center gap-2.5 group"
        >
          <div className="flex h-8 w-8 items-center justify-center rounded-xl bg-gradient-to-br from-accent to-lime-600 shadow-sm ring-1 ring-accent/20">
            <span className="text-sm font-bold text-white">C</span>
          </div>
          <span className="text-lg font-semibold tracking-tight text-foreground">
            cortex
          </span>
        </Link>
      </div>

      {/* Navigation */}
      <nav className="flex-1 px-3 pt-2">
        <p className="px-3 pb-2 text-[11px] font-semibold uppercase tracking-widest text-muted-foreground/60">
          Menu
        </p>
        <ul className="space-y-0.5">
          {navItems.map((item) => {
            const isActive = pathname === item.href;
            const Icon = item.icon;
            return (
              <li key={item.href}>
                <Link
                  href={item.href}
                  className={cn(
                    "group relative flex items-center gap-3 px-3 py-2.5 text-sm font-medium transition-all duration-200 rounded-xl",
                    isActive
                      ? "text-accent-foreground"
                      : "text-sidebar-foreground hover:text-foreground hover:bg-accent/5"
                  )}
                >
                  {isActive && (
                    <motion.div
                      layoutId="sidebar-indicator"
                      className="absolute inset-0 rounded-xl bg-accent/10 border border-accent/20"
                      transition={{ type: "spring", stiffness: 400, damping: 30 }}
                    />
                  )}
                  <Icon className="relative z-10 h-4 w-4" />
                  <span className="relative z-10">{item.label}</span>
                </Link>
              </li>
            );
          })}
        </ul>

        <p className="mt-6 mb-2 px-3 pb-2 text-[11px] font-semibold uppercase tracking-widest text-muted-foreground/60">
          Account
        </p>
        <ul className="space-y-0.5">
          {bottomItems.map((item) => {
            const isActive = pathname === item.href;
            const Icon = item.icon;
            return (
              <li key={item.href}>
                <Link
                  href={item.href}
                  className={cn(
                    "group relative flex items-center gap-3 px-3 py-2.5 text-sm font-medium transition-all duration-200 rounded-xl",
                    isActive
                      ? "text-accent-foreground"
                      : "text-sidebar-foreground hover:text-foreground hover:bg-accent/5"
                  )}
                >
                  {isActive && (
                    <motion.div
                      layoutId={`sidebar-indicator-${item.href}`}
                      className="absolute inset-0 rounded-xl bg-accent/10 border border-accent/20"
                      transition={{ type: "spring", stiffness: 400, damping: 30 }}
                    />
                  )}
                  <Icon className="relative z-10 h-4 w-4" />
                  <span className="relative z-10">{item.label}</span>
                </Link>
              </li>
            );
          })}
        </ul>
      </nav>

      {/* User Card */}
      <div className="border-t border-border/30 px-3 pt-3 pb-2">
        <div className="flex items-center gap-3 px-3 py-2.5 rounded-xl bg-accent/5 border border-accent/10">
          <div className="flex h-8 w-8 items-center justify-center rounded-full bg-gradient-to-br from-accent to-lime-600 text-xs font-semibold text-white shadow-sm ring-1 ring-accent/20">
            A
          </div>
          <div className="flex-1 min-w-0">
            <p className="text-sm font-medium text-foreground truncate">
              Aldry Santos
            </p>
            <p className="text-[11px] text-accent font-medium">
              Pro Member
            </p>
          </div>
          <Zap className="h-3.5 w-3.5 text-accent" />
        </div>

        {/* Focus Mode Toggle */}
        <button className="mt-2 flex w-full items-center gap-3 px-3 py-2 rounded-xl text-xs font-medium text-sidebar-foreground hover:bg-accent/5 hover:text-foreground transition-all">
          <div className="h-3.5 w-3.5 rounded-full border-2 border-muted-foreground/40 flex items-center justify-center">
            <div className="h-2 w-2 rounded-full bg-accent" />
          </div>
          <span>Focus Mode</span>
        </button>
      </div>
    </aside>
  );
}