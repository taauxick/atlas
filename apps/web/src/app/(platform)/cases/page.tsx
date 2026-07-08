"use client";

import { useQuery } from "@tanstack/react-query";
import { motion } from "framer-motion";
import { Briefcase, Plus } from "lucide-react";
import Link from "next/link";

import { Header } from "@/components/layout/header";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent } from "@/components/ui/card";
import { formatRelativeTime } from "@/lib/utils";
import { casesService } from "@/services";
import type { CasePriority, CaseStatus } from "@/types";

const statusVariant: Record<CaseStatus, "default" | "secondary" | "success" | "warning" | "muted"> = {
  OPEN: "default",
  IN_PROGRESS: "secondary",
  UNDER_REVIEW: "warning",
  CLOSED: "muted",
  ARCHIVED: "muted",
};

const priorityVariant: Record<CasePriority, "muted" | "success" | "warning" | "danger"> = {
  LOW: "muted",
  MEDIUM: "success",
  HIGH: "warning",
  CRITICAL: "danger",
};

export default function CasesPage() {
  const { data, isLoading, isError } = useQuery({
    queryKey: ["cases"],
    queryFn: () => casesService.list(),
  });

  return (
    <>
      <Header
        title="Cases"
        description="Investigation case management"
        action={{ label: "New Case", href: "/cases/new" }}
      />
      <main className="flex-1 overflow-y-auto p-6">
        {isLoading ? (
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {Array.from({ length: 6 }).map((_, i) => (
              <div key={i} className="skeleton h-36 rounded-xl" />
            ))}
          </div>
        ) : isError ? (
          <div className="flex flex-col items-center justify-center py-24 text-center">
            <p className="text-sm text-danger">Failed to load cases</p>
            <p className="mt-1 text-xs text-muted">
              Ensure the Atlas API is running on port 8000
            </p>
          </div>
        ) : data?.data.length === 0 ? (
          <div className="flex flex-col items-center justify-center py-24 text-center">
            <Briefcase className="h-10 w-10 text-muted" />
            <h3 className="mt-4 text-lg font-semibold">No cases yet</h3>
            <p className="mt-1 text-sm text-muted">
              Create a case to organize your investigations
            </p>
            <Link
              href="/cases/new"
              className="mt-4 inline-flex items-center gap-2 rounded-lg bg-primary px-4 py-2 text-sm font-medium text-white hover:bg-primary/90"
            >
              <Plus className="h-4 w-4" />
              Create Case
            </Link>
          </div>
        ) : (
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {data?.data.map((caseItem, i) => (
              <motion.div
                key={caseItem.id}
                initial={{ opacity: 0, y: 12 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: i * 0.05 }}
              >
                <Link href={`/cases/${caseItem.id}`}>
                  <Card className="group h-full transition-all duration-300 hover:border-primary/30 hover:bg-white/[0.02]">
                    <CardContent className="p-5">
                      <div className="flex items-start justify-between">
                        <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-primary/10">
                          <Briefcase className="h-4 w-4 text-primary" />
                        </div>
                        <div className="flex gap-1.5">
                          <Badge variant={priorityVariant[caseItem.priority]}>
                            {caseItem.priority}
                          </Badge>
                          <Badge variant={statusVariant[caseItem.status]}>
                            {caseItem.status.replace("_", " ")}
                          </Badge>
                        </div>
                      </div>
                      <h3 className="mt-4 font-semibold group-hover:text-primary transition-colors">
                        {caseItem.title}
                      </h3>
                      {caseItem.description && (
                        <p className="mt-1 line-clamp-2 text-sm text-muted">
                          {caseItem.description}
                        </p>
                      )}
                      <div className="mt-4 flex items-center justify-between text-xs text-muted">
                        <span>
                          {caseItem.investigationCount ?? 0} investigations
                        </span>
                        <span>{formatRelativeTime(caseItem.createdAt)}</span>
                      </div>
                    </CardContent>
                  </Card>
                </Link>
              </motion.div>
            ))}
          </div>
        )}
      </main>
    </>
  );
}
