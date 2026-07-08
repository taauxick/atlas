"use client";

import { ArrowRight, Search } from "lucide-react";

import { CommandPalette } from "@/components/layout/command-palette";
import { Sidebar, SidebarSearchTrigger } from "@/components/layout/sidebar";
import { ThemeToggle } from "@/components/layout/theme-toggle";
import { Button } from "@/components/ui/button";

export function AppShell({ children }: { children: React.ReactNode }) {
  return (
    <div className="relative flex h-[100dvh] overflow-hidden bg-background text-foreground">
      <div className="pointer-events-none absolute inset-0 particle-bg opacity-60" />
      <div className="pointer-events-none absolute inset-0 grid-bg opacity-25" />

      <Sidebar />

      <div className="relative z-10 flex min-w-0 flex-1 flex-col overflow-hidden border-l border-border/70 bg-background/70 backdrop-blur-xl">
        <div className="flex h-16 items-center justify-between gap-4 border-b border-border/70 px-4 lg:px-6">
          <div className="flex min-w-0 items-center gap-3">
            <button
              type="button"
              onClick={() => document.dispatchEvent(new KeyboardEvent("keydown", { key: "k", ctrlKey: true }))}
              className="flex items-center gap-2 rounded-full border border-border/80 bg-white/[0.03] px-3 py-2 text-sm text-muted transition-colors hover:bg-white/[0.06] hover:text-foreground"
            >
              <Search className="h-4 w-4" />
              <span className="hidden sm:inline">Global search</span>
              <kbd className="rounded border border-border/70 bg-white/[0.04] px-1.5 py-0.5 font-mono text-[10px] text-muted">Ctrl K</kbd>
            </button>
            <Button variant="secondary" size="sm" className="hidden gap-2 xl:inline-flex">
              Quick Investigation
              <ArrowRight className="h-4 w-4" />
            </Button>
          </div>
          <ThemeToggle />
        </div>

        <div className="flex min-h-0 flex-1 overflow-hidden">{children}</div>
      </div>

      <CommandPalette />
      <SidebarSearchTrigger />
    </div>
  );
}