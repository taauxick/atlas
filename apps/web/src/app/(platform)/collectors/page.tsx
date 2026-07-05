"use client";

import { useQuery } from "@tanstack/react-query";
import { Activity } from "lucide-react";

import { Header } from "@/components/layout/header";
import { Badge } from "@/components/ui/badge";
import { Card, CardContent } from "@/components/ui/card";
import { dashboardService } from "@/services";

export default function CollectorsPage() {
  const { data, isLoading, isError } = useQuery({
    queryKey: ["collectors"],
    queryFn: dashboardService.getCollectors,
  });

  return (
    <>
      <Header
        title="Collectors"
        description="OSINT and intelligence collection modules"
      />
      <main className="flex-1 overflow-y-auto p-6">
        {isLoading ? (
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {Array.from({ length: 6 }).map((_, i) => (
              <div key={i} className="skeleton h-40 rounded-xl" />
            ))}
          </div>
        ) : isError ? (
          <p className="py-24 text-center text-sm text-danger">
            Failed to load collectors
          </p>
        ) : (
          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {data?.data.map((collector) => (
              <Card
                key={collector.id}
                className="transition-all hover:border-primary/20"
              >
                <CardContent className="p-5">
                  <div className="flex items-start justify-between">
                    <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-secondary/10">
                      <Activity className="h-4 w-4 text-secondary" />
                    </div>
                    <Badge variant={collector.enabled ? "success" : "muted"}>
                      {collector.enabled ? "Active" : "Disabled"}
                    </Badge>
                  </div>
                  <h3 className="mt-4 font-semibold">{collector.name}</h3>
                  <p className="mt-1 text-sm text-muted line-clamp-2">
                    {collector.description}
                  </p>
                  <div className="mt-4 flex flex-wrap gap-1.5">
                    <Badge variant="outline">{collector.category}</Badge>
                    <Badge variant="muted">v{collector.version}</Badge>
                  </div>
                  <div className="mt-3 flex flex-wrap gap-1">
                    {collector.targetTypes.map((t) => (
                      <span
                        key={t}
                        className="rounded bg-white/[0.04] px-1.5 py-0.5 font-mono text-[10px] text-muted"
                      >
                        {t}
                      </span>
                    ))}
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        )}
      </main>
    </>
  );
}
