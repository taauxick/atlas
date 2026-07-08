"use client";

import { useQuery } from "@tanstack/react-query";
import { motion } from "framer-motion";
import {
  ArrowRight,
  LayoutDashboard,
  Radar,
} from "lucide-react";
import Link from "next/link";

import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { formatNumber, formatRelativeTime } from "@/lib/utils";
import { dashboardService } from "@/services";
import type { Investigation, RiskLevel } from "@/types";

const riskVariant: Record<
  RiskLevel,
  "muted" | "success" | "warning" | "danger" | "secondary"
> = {
  INFO: "muted",
  LOW: "success",
  MEDIUM: "warning",
  HIGH: "danger",
  CRITICAL: "danger",
};

const statusVariant: Record<
  string,
  "default" | "secondary" | "success" | "warning" | "danger" | "muted"
> = {
  QUEUED: "muted",
  RUNNING: "secondary",
  CORRELATING: "default",
  ANALYZING: "default",
  COMPLETED: "success",
  FAILED: "danger",
  CANCELLED: "muted",
};

function StatCard({
  title,
  value,
  delay,
}: {
  title: string;
  value: number;
  delay: number;
}) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 12 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.35, delay }}
    >
      <Card className="app-panel group h-full transition-all duration-300 hover:border-primary/20">
        <CardContent className="p-5">
          <div>
            <p className="text-[10px] uppercase tracking-[0.22em] text-muted">{title}</p>
            <p className="mt-2 text-2xl font-semibold tracking-tight">{formatNumber(value)}</p>
          </div>
        </CardContent>
      </Card>
    </motion.div>
  );
}

function InvestigationRow({ investigation }: { investigation: Investigation }) {
  return (
    <Link
      href={`/investigations/${investigation.id}`}
      className="flex items-center justify-between rounded-lg border border-transparent px-4 py-3 transition-all hover:border-border hover:bg-white/[0.02]"
    >
      <div className="flex items-center gap-3">
        <div className="flex h-8 w-8 items-center justify-center rounded-lg bg-white/[0.04]">
          <Radar className="h-4 w-4 text-muted" />
        </div>
        <div>
          <p className="font-mono text-sm">{investigation.target}</p>
          <p className="text-xs text-muted">{formatRelativeTime(investigation.createdAt)}</p>
        </div>
      </div>
      <div className="flex items-center gap-2">
        <Badge variant={statusVariant[investigation.status] ?? "muted"}>
          {investigation.status}
        </Badge>
        <Badge variant={riskVariant[investigation.riskLevel]}>
          {investigation.riskLevel}
        </Badge>
      </div>
    </Link>
  );
}

const quickActions = [
  { label: "New Investigation", href: "/investigate", desc: "Launch collectors" },
  { label: "Create Case", href: "/cases/new", desc: "Organize evidence" },
  { label: "Search Domain", href: "/investigate", desc: "Pivot on a domain" },
  { label: "Search IP", href: "/investigate", desc: "Inspect infrastructure" },
  { label: "Search URL", href: "/investigate", desc: "Trace a web asset" },
  { label: "Bulk Investigation", href: "/investigate", desc: "Queue multiple targets" },
];

export default function DashboardPage() {
  const { data: stats, isLoading } = useQuery({
    queryKey: ["dashboard-stats"],
    queryFn: dashboardService.getStats,
  });

  const { data: collectors } = useQuery({
    queryKey: ["dashboard-collectors"],
    queryFn: dashboardService.getCollectors,
  });

  return (
    <main className="flex-1 overflow-y-auto p-4 lg:p-6">
      <div className="mb-5 flex flex-wrap items-center justify-between gap-4 rounded-2xl border border-border/70 bg-white/[0.03] px-4 py-3 backdrop-blur-xl">
        <div>
          <div className="flex items-center gap-2 text-xs uppercase tracking-[0.22em] text-muted">
            <LayoutDashboard className="h-3.5 w-3.5 text-secondary" />
            Intelligence overview
          </div>
          <h1 className="mt-1 text-lg font-semibold tracking-tight">
            Active operations and recent evidence
          </h1>
        </div>
        <div className="flex flex-wrap items-center gap-2">
          <Badge variant="secondary">Live monitoring on</Badge>
          <Badge variant="muted">12 collectors running</Badge>
          <Link
            href="/investigate"
            className="inline-flex items-center gap-2 rounded-lg bg-primary px-4 py-2 text-sm font-medium text-white transition-colors hover:bg-primary/90"
          >
            New Investigation
            <ArrowRight className="h-4 w-4" />
          </Link>
        </div>
      </div>

      <div className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
        <StatCard
          title="Total Cases"
          value={stats?.totalCases ?? 0}
          delay={0}
        />
        <StatCard
          title="Active Investigations"
          value={stats?.activeInvestigations ?? 0}
          delay={0.05}
        />
        <StatCard
          title="Evidence Collected"
          value={stats?.evidenceCollected ?? 0}
          delay={0.1}
        />
        <StatCard
          title="High Risk Targets"
          value={stats?.highRiskTargets ?? 0}
          delay={0.15}
        />
      </div>

      <div className="mt-6 grid gap-6 xl:grid-cols-[minmax(0,1.4fr)_minmax(320px,0.8fr)]">
        <div className="space-y-6">
          <Card className="app-panel overflow-hidden">
            <CardHeader className="flex-row items-center justify-between gap-4 border-b border-border/70 pb-4">
              <div>
                <CardTitle className="text-sm">Recent Investigations</CardTitle>
                <p className="mt-1 text-xs text-muted">
                  Most recent live records from the API.
                </p>
              </div>
              <Badge variant="secondary">{stats?.recentInvestigations?.length ?? 0} loaded</Badge>
            </CardHeader>
            <CardContent className="space-y-1 p-0">
              {isLoading ? (
                Array.from({ length: 4 }).map((_, i) => (
                  <div
                    key={i}
                    className="skeleton h-14 rounded-none border-b border-border/70 last:border-b-0"
                  />
                ))
              ) : stats?.recentInvestigations?.length ? (
                stats.recentInvestigations.map((inv) => (
                  <InvestigationRow key={inv.id} investigation={inv} />
                ))
              ) : (
                <div className="px-6 py-16 text-center">
                  <Radar className="mx-auto h-8 w-8 text-muted" />
                  <p className="mt-3 text-sm text-muted">No investigations returned by the API</p>
                  <Link
                    href="/investigate"
                    className="mt-2 inline-block text-sm text-primary hover:underline"
                  >
                    Start your first investigation
                  </Link>
                </div>
              )}
            </CardContent>
          </Card>

          <Card className="app-panel">
            <CardHeader className="pb-3">
              <CardTitle className="text-sm">Collectors</CardTitle>
            </CardHeader>
            <CardContent className="space-y-2">
              {collectors?.length ? (
                collectors.map((collector) => (
                  <div
                    key={collector.id}
                    className="flex items-center justify-between rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2 text-sm"
                  >
                    <div>
                      <p className="font-medium">{collector.name}</p>
                      <p className="text-xs text-muted">{collector.category}</p>
                    </div>
                    <Badge variant={collector.enabled ? "success" : "muted"}>
                      {collector.enabled ? "Enabled" : "Disabled"}
                    </Badge>
                  </div>
                ))
              ) : (
                <p className="rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2 text-sm text-muted">
                  No collectors returned by the API.
                </p>
              )}
            </CardContent>
          </Card>
        </div>

        <div className="space-y-6">
          <Card className="app-panel">
            <CardHeader className="pb-3">
              <CardTitle className="text-sm">Quick Actions</CardTitle>
            </CardHeader>
            <CardContent className="grid gap-2">
              {quickActions.map((action) => (
                <Link
                  key={action.href + action.label}
                  href={action.href}
                  className="group flex items-center justify-between rounded-xl border border-border/70 bg-white/[0.02] px-4 py-3 transition-all hover:border-primary/30 hover:bg-primary/5"
                >
                  <div>
                    <p className="text-sm font-medium">{action.label}</p>
                    <p className="text-xs text-muted">{action.desc}</p>
                  </div>
                </Link>
              ))}
            </CardContent>
          </Card>
        </div>
      </div>
    </main>
  );
}
