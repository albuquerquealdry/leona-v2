"use client";

import { mockGoals } from "@/lib/mock/data";
import { PageHeader } from "@/components/editorial/page-header";
import { GoalNarrative } from "@/components/editorial/goal-narrative";
import { EditorialSection } from "@/components/editorial/editorial-section";
import { motion } from "framer-motion";

export default function GoalsPage() {
  return (
    <div className="space-y-8">
      <PageHeader
        title="Objetivos"
        subtitle={`${mockGoals.length} objetivos ativos — Metodologia WOOP`}
      />

      {mockGoals.map((goal, i) => (
        <div key={goal.id}>
          {i > 0 && <div className="editorial-divider" />}
          <EditorialSection delay={i * 0.1}>
            <GoalNarrative
              title={goal.title}
              progress={goal.progress}
              wish={goal.wish}
              outcome={goal.outcome}
              obstacle={goal.obstacle}
              plan={goal.plan}
            />
            <div className="mt-6">
              <span className="text-caption">{goal.category}</span>
            </div>
          </EditorialSection>
        </div>
      ))}
    </div>
  );
}