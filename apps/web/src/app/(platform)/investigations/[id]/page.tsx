"use client";

import { useQuery } from "@tanstack/react-query";
import { motion } from "framer-motion";
import {
  CheckCircle2,
  Clock,
  FileSearch,
  Loader2,
  Shield,
} from "lucide-react";
import Link from "next/link";
import { useParams } from "next/navigation";

import { Header } from "@/components/layout/header";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { investigationsService } from "@/services";
import type { Evidence, InvestigationStatus, RiskLevel } from "@/types";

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

function EvidenceCard({ evidence }: { evidence: Evidence }) {
  return (
    <Card className="transition-all hover:border-primary/20">
      <CardContent className="p-4">
        <div className="flex items-start justify-between gap-3">
          <div className="min-w-0 flex-1">
            <div className="flex items-center gap-2">
              <Badge variant="outline">{evidence.type.replace("_", " ")}</Badge>
              <span className="text-xs text-muted">{evidence.source}</span>
            </div>
            <p className="mt-2 text-sm font-medium">{evidence.title}</p>
            <pre className="mt-3 max-h-48 overflow-auto rounded-lg bg-black/30 p-3 font-mono text-xs text-muted">
              {JSON.stringify(evidence.data, null, 2)}
            </pre>
          </div>
        </div>
        <div className="mt-3 flex items-center justify-between border-t border-border pt-3 text-xs text-muted">
          <span className="font-mono truncate max-w-[200px]">
            SHA256: {evidence.sha256.slice(0, 16)}...
          </span>
          <span>{new Date(evidence.collectedAt).toLocaleString()}</span>
        </div>
      </CardContent>
    </Card>
  );
}

function StatusIndicator({ status }: { status: InvestigationStatus }) {
  if (status === "RUNNING" || status === "QUEUED") {
    return (
      <div className="flex items-center gap-2 text-secondary">
        <Loader2 className="h-4 w-4 animate-spin" />
        <span className="text-sm">Collecting intelligence...</span>
      </div>
    );
  }
  if (status === "COMPLETED") {
    return (
      <div className="flex items-center gap-2 text-success">
        <CheckCircle2 className="h-4 w-4" />
        <span className="text-sm">Investigation complete</span>
      </div>
    );
  }
  return (
    <div className="flex items-center gap-2 text-muted">
      <Clock className="h-4 w-4" />
      <span className="text-sm">{status}</span>
    </div>
  );
}

export default function InvestigationDetailPage() {
  const params = useParams<{ id: string }>();

  const { data: investigation, isLoading } = useQuery({
    queryKey: ["investigation", params.id],
    queryFn: () => investigationsService.get(params.id),
    refetchInterval: (query) => {
      const status = query.state.data?.status;
      if (status === "RUNNING" || status === "QUEUED") return 2000;
      return false;
    },
  });

  const { data: evidenceData } = useQuery({
    queryKey: ["evidence", params.id],
    queryFn: () => investigationsService.getEvidence(params.id),
    enabled: !!investigation,
    refetchInterval: investigation?.status === "RUNNING" ? 2000 : false,
  });

  if (isLoading) {
    return (
      <>
        <Header title="Loading investigation..." />
        <main className="p-6 space-y-4">
          <div className="skeleton h-32 rounded-xl" />
          <div className="skeleton h-64 rounded-xl" />
        </main>
      </>
    );
  }

  if (!investigation) {
    return (
      <>
        <Header title="Investigation not found" />
        <main className="flex flex-1 items-center justify-center">
          <p className="text-muted">This investigation does not exist.</p>
        </main>
      </>
    );
  }

  const evidence = evidenceData?.data ?? [];

  return (
    <>
      <Header
        title={investigation.target}
        description={`${investigation.targetType} investigation`}
      />
      <main className="flex-1 overflow-y-auto p-6">
        <div className="grid gap-6 lg:grid-cols-3">
          <div className="lg:col-span-2 space-y-6">
            <motion.div
              initial={{ opacity: 0, y: 8 }}
              animate={{ opacity: 1, y: 0 }}
            >
              <Card>
                <CardContent className="p-6">
                  <div className="flex items-center justify-between">
                    <StatusIndicator status={investigation.status} />
                    <Badge variant={riskVariant[investigation.riskLevel]}>
                      {investigation.riskLevel} — Score {investigation.riskScore}
                    </Badge>
                  </div>
                  {investigation.summary && (
                    <p className="mt-4 text-sm text-muted">
                      {investigation.summary}
                    </p>
                  )}
                  {(investigation.status === "RUNNING" ||
                    investigation.status === "QUEUED") && (
                    <div className="mt-4 h-1.5 w-full overflow-hidden rounded-full bg-white/[0.06]">
                      <motion.div
                        className="h-full rounded-full bg-gradient-to-r from-primary to-secondary"
                        animate={{ x: ["-100%", "100%"] }}
                        transition={{
                          repeat: Infinity,
                          duration: 1.5,
                          ease: "linear",
                        }}
                        style={{ width: "40%" }}
                      />
                    </div>
                  )}
                </CardContent>
              </Card>
            </motion.div>

            <div>
              <div className="mb-4 flex items-center justify-between">
                <h2 className="flex items-center gap-2 text-sm font-semibold">
                  <FileSearch className="h-4 w-4 text-primary" />
                  Evidence ({evidence.length})
                </h2>
              </div>

              {evidence.length === 0 ? (
                <Card>
                  <CardContent className="py-12 text-center">
                    {investigation.status === "RUNNING" ||
                    investigation.status === "QUEUED" ? (
                      <>
                        <Loader2 className="mx-auto h-8 w-8 animate-spin text-secondary" />
                        <p className="mt-3 text-sm text-muted">
                          Collectors are gathering evidence...
                        </p>
                      </>
                    ) : (
                      <p className="text-sm text-muted">No evidence collected</p>
                    )}
                  </CardContent>
                </Card>
              ) : (
                <div className="space-y-4">
                  {evidence.map((item, i) => (
                    <motion.div
                      key={item.id ?? i}
                      initial={{ opacity: 0, y: 8 }}
                      animate={{ opacity: 1, y: 0 }}
                      transition={{ delay: i * 0.05 }}
                    >
                      <EvidenceCard evidence={item} />
                    </motion.div>
                  ))}
                </div>
              )}
            </div>
          </div>

          <div className="space-y-4">
            <Card>
              <CardHeader>
                <CardTitle className="text-sm">Target Info</CardTitle>
              </CardHeader>
              <CardContent className="space-y-3 text-sm">
                <div className="flex justify-between">
                  <span className="text-muted">Normalized</span>
                  <span className="font-mono text-xs">
                    {investigation.normalizedTarget}
                  </span>
                </div>
                <div className="flex justify-between">
                  <span className="text-muted">Type</span>
                  <span>{investigation.targetType}</span>
                </div>
                <div className="flex justify-between">
                  <span className="text-muted">Case</span>
                  <Link
                    href={`/cases/${investigation.caseId}`}
                    className="text-primary hover:underline font-mono text-xs"
                  >
                    {investigation.caseId}
                  </Link>
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2 text-sm">
                  <Shield className="h-4 w-4" />
                  Risk Assessment
                </CardTitle>
              </CardHeader>
              <CardContent>
                <div className="flex items-center gap-3">
                  <div
                    className={`text-3xl font-bold ${
                      investigation.riskLevel === "CRITICAL" ||
                      investigation.riskLevel === "HIGH"
                        ? "text-danger"
                        : investigation.riskLevel === "MEDIUM"
                          ? "text-warning"
                          : "text-success"
                    }`}
                  >
                    {investigation.riskScore}
                  </div>
                  <div>
                    <Badge variant={riskVariant[investigation.riskLevel]}>
                      {investigation.riskLevel}
                    </Badge>
                  </div>
                </div>
              </CardContent>
            </Card>
          </div>
        </div>
      </main>
    </>
  );
}
