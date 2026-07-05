"use client";

import { useQuery } from "@tanstack/react-query";
import Link from "next/link";
import { useParams } from "next/navigation";

import { Header } from "@/components/layout/header";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { formatRelativeTime } from "@/lib/utils";
import { casesService, investigationsService } from "@/services";

export default function CaseDetailPage() {
  const params = useParams<{ id: string }>();

  const { data: caseData, isLoading } = useQuery({
    queryKey: ["case", params.id],
    queryFn: () => casesService.get(params.id),
  });

  const { data: investigations } = useQuery({
    queryKey: ["investigations", params.id],
    queryFn: () => investigationsService.list({ caseId: params.id }),
    enabled: !!params.id,
  });

  if (isLoading) {
    return (
      <>
        <Header title="Loading..." />
        <main className="p-6">
          <div className="skeleton h-48 rounded-xl" />
        </main>
      </>
    );
  }

  if (!caseData) {
    return (
      <>
        <Header title="Case not found" />
        <main className="flex flex-1 items-center justify-center p-6">
          <p className="text-muted">This case does not exist.</p>
        </main>
      </>
    );
  }

  return (
    <>
      <Header
        title={caseData.title}
        description={`Created ${formatRelativeTime(caseData.createdAt)}`}
        action={{ label: "Investigate", href: `/investigate?caseId=${caseData.id}` }}
      />
      <main className="flex-1 overflow-y-auto p-6">
        <div className="grid gap-6 lg:grid-cols-3">
          <div className="lg:col-span-2 space-y-6">
            <Card>
              <CardHeader>
                <CardTitle className="text-sm">Details</CardTitle>
              </CardHeader>
              <CardContent className="space-y-3">
                {caseData.description && (
                  <p className="text-sm text-muted">{caseData.description}</p>
                )}
                <div className="flex gap-2">
                  <Badge>{caseData.status.replace("_", " ")}</Badge>
                  <Badge variant="warning">{caseData.priority}</Badge>
                </div>
              </CardContent>
            </Card>

            <Card>
              <CardHeader className="flex flex-row items-center justify-between">
                <CardTitle className="text-sm">Investigations</CardTitle>
                <Button size="sm" asChild>
                  <Link href={`/investigate?caseId=${caseData.id}`}>
                    Add Target
                  </Link>
                </Button>
              </CardHeader>
              <CardContent>
                {investigations?.data.length === 0 ? (
                  <p className="py-8 text-center text-sm text-muted">
                    No investigations in this case yet
                  </p>
                ) : (
                  <div className="space-y-2">
                    {investigations?.data.map((inv) => (
                      <Link
                        key={inv.id}
                        href={`/investigations/${inv.id}`}
                        className="flex items-center justify-between rounded-lg border border-border px-4 py-3 transition-colors hover:bg-white/[0.02]"
                      >
                        <span className="font-mono text-sm">{inv.target}</span>
                        <Badge variant="muted">{inv.status}</Badge>
                      </Link>
                    ))}
                  </div>
                )}
              </CardContent>
            </Card>
          </div>

          <Card className="h-fit">
            <CardHeader>
              <CardTitle className="text-sm">Metadata</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3 text-sm">
              <div className="flex justify-between">
                <span className="text-muted">Case ID</span>
                <span className="font-mono text-xs">{caseData.id}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-muted">Investigations</span>
                <span>{caseData.investigationCount ?? 0}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-muted">Private</span>
                <span>{caseData.isPrivate ? "Yes" : "No"}</span>
              </div>
            </CardContent>
          </Card>
        </div>
      </main>
    </>
  );
}
