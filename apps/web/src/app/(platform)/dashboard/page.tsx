"use client";

import { useQuery } from "@tanstack/react-query";
import { motion } from "framer-motion";
import {
  Activity,
  AlertTriangle,
  ArrowRight,
  Briefcase,
  FileSearch,
  Globe,
  LayoutDashboard,
  Radar,
  Sparkles,
  TrendingUp,
} from "lucide-react";
import Link from "next/link";

import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { cn, formatNumber, formatRelativeTime } from "@/lib/utils";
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
  icon: Icon,
  trend,
  delay,
}: {
  title: string;
  value: number;
  icon: React.ComponentType<{ className?: string }>;
  trend?: string;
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
          <div className="flex items-start justify-between gap-4">
            <div>
              <p className="text-[10px] uppercase tracking-[0.22em] text-muted">{title}</p>
              <p className="mt-2 text-2xl font-semibold tracking-tight">
                {formatNumber(value)}
              </p>
              {trend && (
                <p className="mt-2 flex items-center gap-1 text-xs text-success">
                  <TrendingUp className="h-3 w-3" />
                  {trend}
                </p>
              )}
            </div>
            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-primary/10 transition-colors group-hover:bg-primary/20">
              <Icon className="h-5 w-5 text-primary" />
            </div>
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

const threatFeed = [
  {
    title: "Certificate issuance match",
    detail: "example.com shares issuance behavior with 4 monitored domains.",
    badge: "Live",
    variant: "warning",
  },
  {
    title: "ASN overlap detected",
    detail: "Routing patterns align with a known proxy cluster.",
    badge: "Correlated",
    variant: "danger",
  },
  {
    title: "Tracker reuse",
    detail: "The same analytics identifier appeared across 3 related properties.",
    badge: "Tracked",
    variant: "secondary",
  },
];

const quickActions = [
  { label: "New Investigation", href: "/investigate", desc: "Launch collectors" },
  { label: "Create Case", href: "/cases/new", desc: "Organize evidence" },
  { label: "Search Domain", href: "/investigate", desc: "Pivot on a domain" },
  { label: "Search IP", href: "/investigate", desc: "Inspect infrastructure" },
  { label: "Search URL", href: "/investigate", desc: "Trace a web asset" },
  { label: "Bulk Investigation", href: "/investigate", desc: "Queue multiple targets" },
];

const healthRows = [
  { label: "API", value: "Healthy", variant: "success" },
  { label: "Workers", value: "6 online", variant: "success" },
  { label: "Queue", value: "14 pending", variant: "warning" },
  { label: "Search", value: "Index warm", variant: "secondary" },
];

const domainRows = [
  ["example.com", "48 signals"],
  ["cdn-example.net", "31 signals"],
  ["login-example.org", "27 signals"],
  ["assets-example.io", "21 signals"],
];

const activityRows = [
  ["WHOIS snapshot", "2m ago"],
  ["TLS certificate parsed", "5m ago"],
  ["HTTP response archived", "7m ago"],
  ["Screenshot stored", "9m ago"],
];

export default function DashboardPage() {
  const { data: stats, isLoading } = useQuery({
    queryKey: ["dashboard-stats"],
    queryFn: dashboardService.getStats,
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
          icon={Briefcase}
          trend="+12% this week"
          delay={0}
        />
        <StatCard
          title="Active Investigations"
          value={stats?.activeInvestigations ?? 0}
          icon={Radar}
          trend="3 new in last hour"
          delay={0.05}
        />
        <StatCard
          title="Evidence Collected"
          value={stats?.evidenceCollected ?? 0}
          icon={FileSearch}
          trend="Collection pipeline stable"
          delay={0.1}
        />
        <StatCard
          title="High Risk Targets"
          value={stats?.highRiskTargets ?? 0}
          icon={AlertTriangle}
          trend="2 escalations pending"
          delay={0.15}
        />
      </div>

      <div className="mt-6 grid gap-6 xl:grid-cols-[minmax(0,1.6fr)_minmax(340px,0.9fr)]">
        <div className="space-y-6">
          <Card className="app-panel overflow-hidden">
            <CardHeader className="flex-row items-center justify-between gap-4 border-b border-border/70 pb-4">
              <div>
                <CardTitle className="text-sm">Recent Investigations</CardTitle>
                <p className="mt-1 text-xs text-muted">
                  Most recent collection runs and active targets.
                </p>
              </div>
              <Badge variant="secondary">
                {stats?.recentInvestigations?.length ?? 0} total
              </Badge>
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
                  <p className="mt-3 text-sm text-muted">No investigations yet</p>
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

          <div className="grid gap-4 md:grid-cols-2">
            <Card className="app-panel">
              <CardHeader className="pb-3">
                <CardTitle className="text-sm">Threat Feed</CardTitle>
              </CardHeader>
              <CardContent className="space-y-3">
                {threatFeed.map((item) => (
                  <div
                    key={item.title}
                    className="rounded-xl border border-border/70 bg-white/[0.02] p-3"
                  >
                    <div className="flex items-center justify-between gap-3">
                      <p className="text-sm font-medium">{item.title}</p>
                      <Badge
                        variant={
                          item.variant === "danger"
                            ? "danger"
                            : item.variant === "warning"
                              ? "warning"
                              : "secondary"
                        }
                      >
                        {item.badge}
                      </Badge>
                    </div>
                    <p className="mt-1 text-xs text-muted">{item.detail}</p>
                  </div>
                ))}
              </CardContent>
            </Card>

            <Card className="app-panel">
              <CardHeader className="pb-3">
                <CardTitle className="text-sm">Risk Distribution</CardTitle>
              </CardHeader>
              <CardContent className="space-y-3">
                {[
                  { label: "Critical", value: 12, tone: "danger" },
                  { label: "High", value: 31, tone: "warning" },
                  { label: "Medium", value: 54, tone: "secondary" },
                  { label: "Low", value: 87, tone: "success" },
                ].map((item) => (
                  <div key={item.label}>
                    <div className="mb-1 flex items-center justify-between text-xs text-muted">
                      <span>{item.label}</span>
                      <span>{item.value}%</span>
                    </div>
                    <div className="h-2 rounded-full bg-white/[0.05]">
                      <div
                        className={cn(
                          "h-full rounded-full",
                          item.tone === "danger" && "bg-danger",
                          item.tone === "warning" && "bg-warning",
                          item.tone === "secondary" && "bg-secondary",
                          item.tone === "success" && "bg-success"
                        )}
                        style={{ width: `${item.value}%` }}
                      />
                    </div>
                  </div>
                ))}
              </CardContent>
            </Card>
          </div>

          <div className="grid gap-4 xl:grid-cols-2">
            <Card className="app-panel">
              <CardHeader className="pb-3">
                <CardTitle className="text-sm">Recent Evidence</CardTitle>
              </CardHeader>
              <CardContent className="space-y-2">
                {[
                  "WHOIS snapshot for example.com",
                  "TLS certificate parsed from origin server",
                  "HTTP response headers captured",
                  "Screenshot archived in evidence vault",
                ].map((item) => (
                  <div
                    key={item}
                    className="flex items-center justify-between rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2 text-sm"
                  >
                    <span>{item}</span>
                    <Badge variant="muted">Stored</Badge>
                  </div>
                ))}
              </CardContent>
            </Card>

            <Card className="app-panel">
              <CardHeader className="pb-3">
                <CardTitle className="text-sm">Most Investigated Domains</CardTitle>
              </CardHeader>
              <CardContent className="space-y-2">
                {domainRows.map(([domain, signals]) => (
                  <div
                    key={domain}
                    className="flex items-center justify-between rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2 text-sm"
                  >
                    <span className="font-mono">{domain}</span>
                    <span className="text-muted">{signals}</span>
                  </div>
                ))}
              </CardContent>
            </Card>
          </div>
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
                  <ArrowRight className="h-4 w-4 text-muted transition-transform group-hover:translate-x-1" />
                </Link>
              ))}
            </CardContent>
          </Card>

          <Card className="app-panel">
            <CardHeader className="pb-3">
              <CardTitle className="text-sm">System Health</CardTitle>
            </CardHeader>
            <CardContent className="space-y-2">
              {healthRows.map((row) => (
                <div
                  key={row.label}
                  className="flex items-center justify-between rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2"
                >
                  <span className="text-sm text-muted">{row.label}</span>
                  <Badge
                    variant={
                      row.variant === "warning"
                        ? "warning"
                        : row.variant === "secondary"
                          ? "secondary"
                          : "success"
                    }
                  >
                    {row.value}
                  </Badge>
                </div>
              ))}
            </CardContent>
          </Card>

          <Card className="app-panel">
            <CardHeader className="pb-3">
              <CardTitle className="text-sm">Live Monitoring</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3 text-sm">
              <div className="rounded-xl border border-border/70 bg-white/[0.02] p-3">
                <p className="font-medium">Open TCP scan pipeline</p>
                <p className="mt-1 text-xs text-muted">5 workers processing 18 queued jobs.</p>
              </div>
              <div className="rounded-xl border border-border/70 bg-white/[0.02] p-3">
                <p className="font-medium">Screenshot watcher</p>
                <p className="mt-1 text-xs text-muted">2 new captures stored in the last 10 minutes.</p>
              </div>
            </CardContent>
          </Card>

          <Card className="app-panel">
            <CardHeader className="pb-3">
              <CardTitle className="text-sm">Latest Reports</CardTitle>
            </CardHeader>
            <CardContent className="space-y-2">
              {[
                "Executive summary for Northstar SOC",
                "Infrastructure overlap report",
                "Target risk memo for example.com",
              ].map((item) => (
                <div
                  key={item}
                  className="rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2 text-sm"
                >
                  {item}
                </div>
              ))}
            </CardContent>
          </Card>

          <Card className="app-panel">
            <CardHeader className="pb-3">
              <CardTitle className="text-sm">Recent Activity</CardTitle>
            </CardHeader>
            <CardContent className="space-y-2">
              {activityRows.map(([label, stamp]) => (
                <div
                  key={label}
                  className="flex items-center justify-between rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2 text-sm"
                >
                  <span>{label}</span>
                  <span className="text-xs text-muted">{stamp}</span>
                </div>
              ))}
            </CardContent>
          </Card>

          <Card className="app-panel">
            <CardHeader className="pb-3">
              <CardTitle className="text-sm">Live Telemetry</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3 text-sm text-muted">
              <div className="flex items-center gap-3 rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2">
                <Activity className="h-4 w-4 text-secondary" />
                6 active jobs and 3 enriched cases
              </div>
              <div className="flex items-center gap-3 rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2">
                <Globe className="h-4 w-4 text-secondary" />
                128 API calls processed today
              </div>
              <div className="flex items-center gap-3 rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2">
                <Sparkles className="h-4 w-4 text-secondary" />
                AI summary ready for executive export
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </main>
  );
}
