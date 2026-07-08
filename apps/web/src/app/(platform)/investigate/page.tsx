"use client";

import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { motion } from "framer-motion";
import {
  ArrowRight,
  Globe,
  Loader2,
  Radar,
  Search,
  Shield,
} from "lucide-react";
import { useRouter } from "next/navigation";
import { useState } from "react";

import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { casesService, dashboardService, investigationsService } from "@/services";
import { detectTargetType } from "@/types";

export default function InvestigatePage() {
  const [target, setTarget] = useState("");
  const [selectedCaseId, setSelectedCaseId] = useState<string>("");
  const router = useRouter();
  const queryClient = useQueryClient();

  const { data: casesData } = useQuery({
    queryKey: ["cases"],
    queryFn: () => casesService.list(1, 50),
  });

  const { data: collectors } = useQuery({
    queryKey: ["dashboard-collectors"],
    queryFn: dashboardService.getCollectors,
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
      <div className="grid min-h-full w-full gap-4 xl:grid-cols-[320px_minmax(0,1fr)]">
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
                placeholder="Enter a target"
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
            </div>

            {investigateMutation.isError && (
              <p className="text-sm text-danger">
                Failed to start investigation. Ensure the API is running.
              </p>
            )}

            <div className="space-y-2 rounded-xl border border-border/70 bg-white/[0.02] p-4 text-sm text-muted">
              <div className="flex items-center justify-between">
                <span>Collectors ready</span>
                <Badge variant="success">{collectors?.filter((collector) => collector.enabled).length ?? 0} online</Badge>
              </div>
              <div>Live collectors are loaded from the platform API.</div>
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
              </div>

              <div className="rounded-xl border border-border/70 bg-white/[0.02] p-4 text-sm text-muted">
                This screen launches a real investigation. Results appear on the investigation details page after the API returns data.
              </div>
            </CardContent>
          </Card>

          <Card className="app-panel">
            <CardContent className="space-y-3 p-4">
              <div className="flex items-center gap-2 text-xs uppercase tracking-[0.22em] text-muted">
                <Shield className="h-3.5 w-3.5 text-secondary" />
                Available collectors
              </div>
              <div className="space-y-2">
                {collectors?.length ? (
                  collectors.map((collector) => (
                    <div
                      key={collector.id}
                      className="flex items-center justify-between rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2 text-sm"
                    >
                      <div>
                        <p className="font-medium text-foreground">{collector.name}</p>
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
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </main>
  );
}
