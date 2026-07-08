"use client";

import { useQuery } from "@tanstack/react-query";
import { Radar } from "lucide-react";
import Link from "next/link";

import { Header } from "@/components/layout/header";
import { Badge } from "@/components/ui/badge";
import { formatRelativeTime } from "@/lib/utils";
import { investigationsService } from "@/services";
import type { InvestigationStatus, RiskLevel } from "@/types";

const statusVariant: Record<
  InvestigationStatus,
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

export default function InvestigationsPage() {
  const { data, isLoading, isError } = useQuery({
    queryKey: ["investigations"],
    queryFn: () => investigationsService.list(),
    refetchInterval: 5000,
  });

  return (
    <>
      <Header
        title="Investigations"
        description="All active and completed intelligence operations"
        action={{ label: "New Investigation", href: "/investigate" }}
      />
      <main className="flex-1 overflow-y-auto p-6">
        {isLoading ? (
          <div className="space-y-3">
            {Array.from({ length: 5 }).map((_, i) => (
              <div key={i} className="skeleton h-16 rounded-lg" />
            ))}
          </div>
        ) : isError ? (
          <p className="text-center text-sm text-danger py-24">
            Failed to load investigations. Is the API running?
          </p>
        ) : data?.data.length === 0 ? (
          <div className="flex flex-col items-center py-24 text-center">
            <Radar className="h-10 w-10 text-muted" />
            <p className="mt-4 text-sm text-muted">No investigations yet</p>
            <Link href="/investigate" className="mt-2 text-sm text-primary hover:underline">
              Start investigating
            </Link>
          </div>
        ) : (
          <div className="rounded-xl border border-border overflow-hidden">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b border-border bg-white/[0.02]">
                  <th className="px-4 py-3 text-left font-medium text-muted">Target</th>
                  <th className="px-4 py-3 text-left font-medium text-muted">Type</th>
                  <th className="px-4 py-3 text-left font-medium text-muted">Status</th>
                  <th className="px-4 py-3 text-left font-medium text-muted">Risk</th>
                  <th className="px-4 py-3 text-left font-medium text-muted">Evidence</th>
                  <th className="px-4 py-3 text-left font-medium text-muted">Created</th>
                </tr>
              </thead>
              <tbody>
                {data?.data.map((inv) => (
                  <tr
                    key={inv.id}
                    className="border-b border-border transition-colors hover:bg-white/[0.02]"
                  >
                    <td className="px-4 py-3">
                      <Link
                        href={`/investigations/${inv.id}`}
                        className="font-mono hover:text-primary transition-colors"
                      >
                        {inv.target}
                      </Link>
                    </td>
                    <td className="px-4 py-3 text-muted">{inv.targetType}</td>
                    <td className="px-4 py-3">
                      <Badge variant={statusVariant[inv.status]}>{inv.status}</Badge>
                    </td>
                    <td className="px-4 py-3">
                      <Badge variant={riskVariant[inv.riskLevel]}>{inv.riskLevel}</Badge>
                    </td>
                    <td className="px-4 py-3 text-muted">{inv.evidenceCount ?? 0}</td>
                    <td className="px-4 py-3 text-muted">
                      {formatRelativeTime(inv.createdAt)}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </main>
    </>
  );
}
