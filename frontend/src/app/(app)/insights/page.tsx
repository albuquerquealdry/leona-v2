"use client";

import { mockInsights, mockFlowWeek, mockBehaviorSignals } from "@/lib/mock/data";
import { PageHeader } from "@/components/editorial/page-header";
import { EditorialSection } from "@/components/editorial/editorial-section";
import { MetricHighlight } from "@/components/editorial/metric-highlight";
import { FlowTimeline } from "@/components/editorial/flow-timeline";

export default function InsightsPage() {
  return (
    <div className="space-y-8">
      <PageHeader
        title="Insights"
        subtitle="Padrões comportamentais identificados — Seu comportamento em narrativa"
      />

      {/* Key Metrics in Editorial Style */}
      <EditorialSection>
        <p className="text-small mb-8">Métricas Principais</p>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          {mockInsights.map((insight, i) => (
            <MetricHighlight
              key={insight.id}
              label={insight.title}
              value={insight.value}
              narrative={insight.description}
              delay={i * 0.1}
            />
          ))}
        </div>
      </EditorialSection>

      <div className="editorial-divider" />

      {/* Flow Timeline */}
      <EditorialSection>
        <FlowTimeline data={mockFlowWeek} />
      </EditorialSection>

      <div className="editorial-divider" />

      {/* Behavior Signals */}
      <EditorialSection>
        <p className="text-small mb-8">Perfil Comportamental</p>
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
    </div>
  );
}