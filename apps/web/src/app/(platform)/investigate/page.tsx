"use client";

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { motion } from "framer-motion";
import {
  ArrowRight,
  CheckCircle2,
  Clock3,
  Copy,
  Download,
  Globe,
  Loader2,
  Radar,
  Search,
  Shield,
  Sparkles,
  TerminalSquare,
} from "lucide-react";
import { useRouter } from "next/navigation";
import { useState } from "react";

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { cn } from "@/lib/utils";
import { casesService, investigationsService } from "@/services";
import { detectTargetType } from "@/types";

const investigationTabs = [
  "Overview",
  "WHOIS",
  "DNS",
  "Certificates",
  "Subdomains",
  "Infrastructure",
  "Headers",
  "Cookies",
  "JavaScript",
  "Threat Intel",
  "Screenshots",
  "Timeline",
  "Graph",
  "Evidence",
  "AI Summary",
];

const resultCards = [
  {
    title: "Risk Score",
    description: "Medium risk with infrastructure overlap.",
    status: "Rising",
    timestamp: "Updated 2m ago",
  },
  {
    title: "WHOIS Summary",
    description: "Registrant data changed within the last 90 days.",
    status: "Reviewed",
    timestamp: "Updated 3m ago",
  },
  {
    title: "DNS Summary",
    description: "Multiple hostnames resolve to the same edge cluster.",
    status: "Correlated",
    timestamp: "Updated 4m ago",
  },
  {
    title: "Hosting",
    description: "Shared cloud hosting with CDN fronting.",
    status: "Observed",
    timestamp: "Updated 4m ago",
  },
  {
    title: "SSL",
    description: "Certificate chain shows a recent issuance pattern.",
    status: "Parsed",
    timestamp: "Updated 5m ago",
  },
  {
    title: "Screenshot",
    description: "Rendered login surface archived in evidence vault.",
    status: "Stored",
    timestamp: "Updated 7m ago",
  },
];

const evidenceRows = [
  "WHOIS JSON snapshot",
  "DNS A / CNAME records",
  "TLS certificate chain",
  "HTTP response archive",
  "Page screenshot capture",
];

const timelineRows = [
  "Evidence collected from DNS and WHOIS modules",
  "Risk score recalculated after certificate correlation",
  "Screenshot queued for analyst review",
  "AI summary prepared for executive report",
];

export default function InvestigatePage() {
  const [target, setTarget] = useState("");
  const [selectedCaseId, setSelectedCaseId] = useState<string>("");
  const router = useRouter();
  const queryClient = useQueryClient();

  const { data: casesData } = useQuery({
    queryKey: ["cases"],
    queryFn: () => casesService.list(1, 50),
  });

  const createCaseMutation = useMutation({
    mutationFn: () =>
      casesService.create({
        title: `Investigation: ${target}`,
        description: `Auto-created case for target ${target}`,
        priority: "MEDIUM",
      }),
  });

  const investigateMutation = useMutation({
    mutationFn: async () => {
      let caseId = selectedCaseId;

      if (!caseId) {
        const newCase = await createCaseMutation.mutateAsync();
        caseId = newCase.id;
      }

      return investigationsService.create({
        caseId,
        target: target.trim(),
        targetType: detectTargetType(target),
      });
    },
    onSuccess: (investigation) => {
      queryClient.invalidateQueries({ queryKey: ["dashboard-stats"] });
      queryClient.invalidateQueries({ queryKey: ["investigations"] });
      router.push(`/investigations/${investigation.id}`);
    },
  });

  const detectedType = target.trim() ? detectTargetType(target) : null;
  const isPending = investigateMutation.isPending || createCaseMutation.isPending;

  return (
    <main className="flex min-h-0 flex-1 overflow-y-auto p-4 lg:p-6">
      <div className="grid min-h-full w-full gap-4 xl:grid-cols-[300px_minmax(0,1fr)_340px]">
        <Card className="app-panel h-fit xl:sticky xl:top-4">
          <CardContent className="space-y-4 p-4">
            <div className="rounded-xl border border-border/70 bg-white/[0.03] p-4">
              <div className="flex items-center gap-2 text-xs uppercase tracking-[0.22em] text-muted">
                <Radar className="h-3.5 w-3.5 text-secondary" />
                Target intake
              </div>
              <p className="mt-2 text-sm text-muted">
                Domain, URL, IP, email, hash, or ASN.
              </p>
            </div>

            <div className="relative">
              <Search className="absolute left-3 top-1/2 h-4 w-4 -translate-y-1/2 text-muted" />
              <Input
                value={target}
                onChange={(e) => setTarget(e.target.value)}
                onKeyDown={(e) => {
                  if (e.key === "Enter" && target.trim() && !isPending) {
                    investigateMutation.mutate();
                  }
                }}
                placeholder="example.com"
                className="h-12 pl-10 font-mono text-base"
                autoFocus
              />
            </div>

            {detectedType && (
              <motion.div
                initial={{ opacity: 0, y: 8 }}
                animate={{ opacity: 1, y: 0 }}
                className="flex items-center gap-2 rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2"
              >
                <span className="text-xs text-muted">Detected type:</span>
                <Badge variant="secondary">{detectedType}</Badge>
              </motion.div>
            )}

            {casesData?.data && casesData.data.length > 0 && (
              <div>
                <label className="text-xs font-medium uppercase tracking-[0.18em] text-muted">
                  Assign to case
                </label>
                <select
                  value={selectedCaseId}
                  onChange={(e) => setSelectedCaseId(e.target.value)}
                  className="mt-2 flex h-10 w-full rounded-lg border border-border bg-input px-3 text-sm outline-none focus:ring-2 focus:ring-ring"
                >
                  <option value="">Create new case automatically</option>
                  {casesData.data.map((c) => (
                    <option key={c.id} value={c.id}>
                      {c.title}
                    </option>
                  ))}
                </select>
              </div>
            )}

            <div className="grid gap-2 sm:grid-cols-2 xl:grid-cols-1">
              <Button
                className="h-11 w-full"
                disabled={!target.trim() || isPending}
                onClick={() => investigateMutation.mutate()}
              >
                {isPending ? (
                  <>
                    <Loader2 className="h-4 w-4 animate-spin" />
                    Launching collectors...
                  </>
                ) : (
                  <>
                    Run Investigation
                    <ArrowRight className="h-4 w-4" />
                  </>
                )}
              </Button>
              <Button variant="secondary" className="h-11">
                Generate Report
                <Download className="h-4 w-4" />
              </Button>
            </div>

            {investigateMutation.isError && (
              <p className="text-sm text-danger">
                Failed to start investigation. Ensure the API is running.
              </p>
            )}

            <div className="space-y-2 rounded-xl border border-border/70 bg-white/[0.02] p-4 text-sm text-muted">
              <div className="flex items-center justify-between">
                <span>Collectors ready</span>
                <Badge variant="success">3 online</Badge>
              </div>
              <div>DNS, WHOIS, and HTTP workers are warmed.</div>
            </div>
          </CardContent>
        </Card>

        <div className="min-h-0 space-y-4">
          <Card className="app-panel">
            <CardContent className="space-y-4 p-4 lg:p-5">
              <div className="flex flex-wrap items-start justify-between gap-4">
                <div>
                  <div className="flex items-center gap-2 text-xs uppercase tracking-[0.22em] text-muted">
                    <Globe className="h-3.5 w-3.5 text-secondary" />
                    Investigation workspace
                  </div>
                  <h1 className="mt-2 text-2xl font-semibold tracking-tight">
                    Dense target analysis and evidence orchestration
                  </h1>
                </div>
                <div className="flex flex-wrap items-center gap-2">
                  <Badge variant="secondary">Status ready</Badge>
                  <Badge variant="muted">Risk engine online</Badge>
                  <Badge variant="warning">Screenshot queue warm</Badge>
                </div>
              </div>

              <div className="grid gap-3 rounded-xl border border-border/70 bg-white/[0.02] p-3 sm:grid-cols-2 xl:grid-cols-4">
                {[
                  ["Target", target || "Awaiting input"],
                  ["Status", isPending ? "Running" : "Idle"],
                  ["Country", "United States"],
                  ["ASN", "AS16509"],
                ].map(([label, value]) => (
                  <div
                    key={label}
                    className="rounded-lg border border-border/70 bg-background/70 px-3 py-2"
                  >
                    <p className="text-[10px] uppercase tracking-[0.18em] text-muted">{label}</p>
                    <p className="mt-1 text-sm font-medium">{value}</p>
                  </div>
                ))}
              </div>

              <div className="flex flex-wrap gap-2">
                {investigationTabs.map((tab, index) => (
                  <button
                    key={tab}
                    type="button"
                    className={cn(
                      "rounded-full border px-3 py-1.5 text-xs transition-colors",
                      index === 0
                        ? "border-primary/30 bg-primary/10 text-primary"
                        : "border-border/70 bg-white/[0.02] text-muted hover:bg-white/[0.05] hover:text-foreground"
                    )}
                  >
                    {tab}
                  </button>
                ))}
              </div>
            </CardContent>
          </Card>

          <div className="grid gap-4 xl:grid-cols-2">
            {resultCards.map((card) => (
              <Card key={card.title} className="app-panel">
                <CardContent className="space-y-3 p-4">
                  <div className="flex items-start justify-between gap-3">
                    <div>
                      <h2 className="text-sm font-semibold">{card.title}</h2>
                      <p className="mt-1 text-xs text-muted">{card.description}</p>
                    </div>
                    <Badge variant="secondary">{card.status}</Badge>
                  </div>
                  <div className="flex items-center justify-between text-xs text-muted">
                    <span>{card.timestamp}</span>
                    <div className="flex items-center gap-2">
                      <Button variant="ghost" size="sm" className="h-8 px-2">
                        <Copy className="h-3.5 w-3.5" />
                      </Button>
                      <Button variant="ghost" size="sm" className="h-8 px-2">
                        <Download className="h-3.5 w-3.5" />
                      </Button>
                    </div>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>

          <div className="grid gap-4 lg:grid-cols-2">
            <Card className="app-panel">
              <CardContent className="p-4">
                <div className="flex items-center justify-between">
                  <h2 className="text-sm font-semibold">AI Summary</h2>
                  <Badge variant="secondary">Draft ready</Badge>
                </div>
                <div className="mt-4 space-y-3 rounded-xl border border-border/70 bg-white/[0.02] p-4 text-sm text-muted">
                  <p>
                    Atlas correlates DNS, WHOIS, and TLS fingerprints to reduce analyst triage time.
                  </p>
                  <p>
                    The target shows shared infrastructure with a known tracker cluster and recent certificate churn.
                  </p>
                </div>
              </CardContent>
            </Card>

            <Card className="app-panel">
              <CardContent className="p-4">
                <div className="flex items-center justify-between">
                  <h2 className="text-sm font-semibold">Evidence</h2>
                  <Badge variant="muted">{evidenceRows.length} items</Badge>
                </div>
                <div className="mt-4 space-y-2">
                  {evidenceRows.map((item) => (
                    <div
                      key={item}
                      className="flex items-center justify-between rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2 text-sm"
                    >
                      <span>{item}</span>
                      <Badge variant="muted">JSON</Badge>
                    </div>
                  ))}
                </div>
              </CardContent>
            </Card>
          </div>
        </div>

        <div className="space-y-4">
          <Card className="app-panel">
            <CardContent className="space-y-4 p-4">
              <div className="flex items-center gap-2 text-xs uppercase tracking-[0.22em] text-muted">
                <Sparkles className="h-3.5 w-3.5 text-secondary" />
                AI Assistant
              </div>
              <div className="rounded-xl border border-border/70 bg-white/[0.02] p-4 text-sm text-muted">
                Ask for a risk explanation, executive summary, or next-step suggestion.
              </div>
              <Button className="w-full justify-between" variant="secondary">
                Explain current risk
                <ArrowRight className="h-4 w-4" />
              </Button>
              <Button className="w-full justify-between" variant="secondary">
                Generate executive summary
                <ArrowRight className="h-4 w-4" />
              </Button>
            </CardContent>
          </Card>

          <Card className="app-panel">
            <CardContent className="space-y-3 p-4">
              <div className="flex items-center gap-2 text-xs uppercase tracking-[0.22em] text-muted">
                <Clock3 className="h-3.5 w-3.5 text-secondary" />
                Timeline
              </div>
              {timelineRows.map((row) => (
                <div
                  key={row}
                  className="flex items-start gap-3 rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2 text-sm"
                >
                  <CheckCircle2 className="mt-0.5 h-4 w-4 text-success" />
                  <span className="text-muted">{row}</span>
                </div>
              ))}
            </CardContent>
          </Card>

          <Card className="app-panel">
            <CardContent className="space-y-3 p-4">
              <div className="flex items-center gap-2 text-xs uppercase tracking-[0.22em] text-muted">
                <TerminalSquare className="h-3.5 w-3.5 text-secondary" />
                Console
              </div>
              <div className="rounded-xl border border-border/70 bg-[#040405] p-4 font-mono text-[11px] leading-5 text-muted">
                <div>&gt; preparing target profile</div>
                <div>&gt; DNS collector completed</div>
                <div>&gt; TLS fingerprint matched</div>
                <div>&gt; waiting for HTTP enrichment</div>
              </div>
            </CardContent>
          </Card>

          <Card className="app-panel">
            <CardContent className="space-y-3 p-4 text-sm text-muted">
              <div className="flex items-center gap-2 text-xs uppercase tracking-[0.22em] text-muted">
                <Shield className="h-3.5 w-3.5 text-secondary" />
                Controls
              </div>
              <Button variant="secondary" className="w-full justify-between">
                Refresh
                <ArrowRight className="h-4 w-4" />
              </Button>
              <Button variant="secondary" className="w-full justify-between">
                Export
                <ArrowRight className="h-4 w-4" />
              </Button>
              <Button variant="secondary" className="w-full justify-between">
                Share
                <ArrowRight className="h-4 w-4" />
              </Button>
            </CardContent>
          </Card>
        </div>
      </div>
    </main>
  );
}
