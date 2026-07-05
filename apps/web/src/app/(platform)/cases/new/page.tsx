"use client";

import { useMutation, useQueryClient } from "@tanstack/react-query";
import { useRouter } from "next/navigation";
import { useState } from "react";

import { Header } from "@/components/layout/header";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { casesService } from "@/services";

export default function NewCasePage() {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [priority, setPriority] = useState("MEDIUM");
  const router = useRouter();
  const queryClient = useQueryClient();

  const mutation = useMutation({
    mutationFn: () =>
      casesService.create({ title, description: description || undefined, priority }),
    onSuccess: (newCase) => {
      queryClient.invalidateQueries({ queryKey: ["cases"] });
      router.push(`/cases/${newCase.id}`);
    },
  });

  return (
    <>
      <Header title="New Case" description="Create an investigation case" />
      <main className="flex flex-1 justify-center overflow-y-auto p-6">
        <Card className="w-full max-w-lg">
          <CardContent className="space-y-4 p-6">
            <div>
              <label className="text-xs font-medium text-muted">Title</label>
              <Input
                value={title}
                onChange={(e) => setTitle(e.target.value)}
                placeholder="Phishing campaign investigation"
                className="mt-1.5"
              />
            </div>
            <div>
              <label className="text-xs font-medium text-muted">
                Description
              </label>
              <textarea
                value={description}
                onChange={(e) => setDescription(e.target.value)}
                placeholder="Describe the scope and objectives..."
                rows={4}
                className="mt-1.5 flex w-full rounded-lg border border-border bg-input px-3 py-2 text-sm outline-none focus:ring-2 focus:ring-ring resize-none"
              />
            </div>
            <div>
              <label className="text-xs font-medium text-muted">Priority</label>
              <select
                value={priority}
                onChange={(e) => setPriority(e.target.value)}
                className="mt-1.5 flex h-10 w-full rounded-lg border border-border bg-input px-3 text-sm outline-none focus:ring-2 focus:ring-ring"
              >
                <option value="LOW">Low</option>
                <option value="MEDIUM">Medium</option>
                <option value="HIGH">High</option>
                <option value="CRITICAL">Critical</option>
              </select>
            </div>
            <Button
              className="w-full"
              disabled={!title.trim() || mutation.isPending}
              onClick={() => mutation.mutate()}
            >
              {mutation.isPending ? "Creating..." : "Create Case"}
            </Button>
          </CardContent>
        </Card>
      </main>
    </>
  );
}
