"use client";

import { AnimatePresence, motion } from "framer-motion";
import {
  Activity,
  ArrowRight,
  Bell,
  Briefcase,
  ChevronDown,
  Clock3,
  FileText,
  Globe,
  Layers3,
  LayoutDashboard,
  PanelRight,
  Radar,
  Search,
  Shield,
  Sparkles,
  TerminalSquare,
  Users,
} from "lucide-react";
import { useState } from "react";

import { CommandPalette } from "@/components/layout/command-palette";
import { Sidebar, SidebarSearchTrigger } from "@/components/layout/sidebar";
import { ThemeToggle } from "@/components/layout/theme-toggle";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";

function ShellBadge({ children }: { children: React.ReactNode }) {
  return (
    <div className="inline-flex items-center gap-2 rounded-full border border-border/80 bg-white/[0.03] px-3 py-1 text-xs text-muted backdrop-blur-xl">
      {children}
    </div>
  );
}

function CardBlock({
  title,
  icon: Icon,
  children,
}: {
  title: string;
  icon: React.ComponentType<{ className?: string }>;
  children: React.ReactNode;
}) {
  return (
    <div className="rounded-xl border border-border/70 bg-background/80 p-4 shadow-[0_1px_0_rgba(255,255,255,0.02),0_18px_50px_rgba(0,0,0,0.22)]">
      <div className="flex items-center gap-2 text-xs font-medium uppercase tracking-[0.18em] text-muted">
        <Icon className="h-3.5 w-3.5 text-secondary" />
        {title}
      </div>
      <div className="mt-3">{children}</div>
    </div>
  );
}

function InspectorPanel() {
  return (
    <aside className="hidden w-[336px] shrink-0 flex-col border-l border-border/70 bg-card/40 backdrop-blur-2xl 2xl:flex">
      <div className="border-b border-border/70 px-4 py-3">
        <p className="text-xs uppercase tracking-[0.24em] text-muted">Inspector</p>
        <p className="mt-1 text-sm font-medium">Live context</p>
      </div>
      <div className="flex min-h-0 flex-1 flex-col gap-3 overflow-y-auto p-4">
        <CardBlock title="Active Investigation" icon={Radar}>
          <p className="text-sm text-foreground">example.com</p>
          <p className="mt-1 text-xs text-muted">Medium risk, collecting DNS, WHOIS, TLS, HTTP, and screenshot evidence.</p>
          <div className="mt-3 flex flex-wrap gap-2">
            <Badge variant="warning">Running</Badge>
            <Badge variant="secondary">47 evidence</Badge>
          </div>
        </CardBlock>

        <CardBlock title="Assistant" icon={Sparkles}>
          <p className="text-sm text-foreground">Suggest next steps for this target.</p>
          <p className="mt-1 text-xs text-muted">Correlate shared CDN, registrar overlap, and recent certificate issuance.</p>
          <Button size="sm" variant="secondary" className="mt-3 w-full justify-between">
            Ask Atlas
            <ArrowRight className="h-4 w-4" />
          </Button>
        </CardBlock>

        <CardBlock title="Evidence" icon={FileText}>
          <div className="space-y-2 text-xs text-muted">
            <div className="flex items-center justify-between rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2">
              <span>WHOIS snapshot</span>
              <span>2m ago</span>
            </div>
            <div className="flex items-center justify-between rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2">
              <span>TLS certificate</span>
              <span>5m ago</span>
            </div>
            <div className="flex items-center justify-between rounded-lg border border-border/70 bg-white/[0.02] px-3 py-2">
              <span>HTTP response</span>
              <span>7m ago</span>
            </div>
          </div>
        </CardBlock>

        <CardBlock title="Timeline" icon={Clock3}>
          <div className="space-y-2 text-xs text-muted">
            <p>DNS enrichment completed</p>
            <p>Tracker match found in same ASN</p>
            <p>Screenshot stored in evidence vault</p>
          </div>
        </CardBlock>
      </div>
    </aside>
  );
}

function ConsolePanel() {
  const [collapsed, setCollapsed] = useState(false);
  const consoleRows = [
    { tone: "success", text: "DNS collector completed for example.com" },
    { tone: "primary", text: "HTTP headers correlated with known tracker pattern" },
    { tone: "warning", text: "Risk score elevated after ASN overlap analysis" },
  ];

  return (
    <footer className="border-t border-border/70 bg-card/50 backdrop-blur-2xl">
      <div className="flex items-center justify-between border-b border-border/70 px-4 py-2">
        <div className="flex items-center gap-2 text-xs uppercase tracking-[0.2em] text-muted">
          <TerminalSquare className="h-3.5 w-3.5 text-secondary" />
          Console
        </div>
        <Button size="sm" variant="ghost" onClick={() => setCollapsed((value) => !value)}>
          {collapsed ? "Expand" : "Collapse"}
          <PanelRight className={cn("h-4 w-4 transition-transform", collapsed && "rotate-180")} />
        </Button>
      </div>
      <AnimatePresence initial={false}>
        {!collapsed && (
          <motion.div
            initial={{ height: 0, opacity: 0 }}
            animate={{ height: 208, opacity: 1 }}
            exit={{ height: 0, opacity: 0 }}
            transition={{ duration: 0.18 }}
            className="overflow-hidden"
          >
            <div className="grid h-full gap-3 p-4 md:grid-cols-[1.15fr_0.85fr]">
              <div className="rounded-xl border border-border/70 bg-[#040405] p-4 font-mono text-[11px] leading-5 text-muted shadow-[inset_0_1px_0_rgba(255,255,255,0.03)]">
                {consoleRows.map((row) => (
                  <div key={row.text} className="flex items-start gap-2">
                    <span
                      className={cn(
                        "mt-1 h-1.5 w-1.5 shrink-0 rounded-full",
                        row.tone === "success" && "bg-success",
                        row.tone === "primary" && "bg-primary",
                        row.tone === "warning" && "bg-warning"
                      )}
                    />
                    <span>{row.text}</span>
                  </div>
                ))}
                <div className="mt-3 flex items-center gap-2 text-secondary">
                  <span>&gt;</span>
                  <span>Running enrichment pipeline for example.com</span>
                </div>
              </div>
              <div className="grid gap-2 sm:grid-cols-2">
                {[
                  { label: "Background Jobs", value: "6 active", icon: Activity },
                  { label: "API Calls", value: "128 today", icon: Globe },
                  { label: "Errors", value: "0 critical", icon: Shield },
                  { label: "Progress", value: "79% complete", icon: Layers3 },
                ].map((item) => (
                  <div
                    key={item.label}
                    className="rounded-xl border border-border/70 bg-background/80 p-4"
                  >
                    <item.icon className="h-4 w-4 text-secondary" />
                    <p className="mt-3 text-xs uppercase tracking-[0.18em] text-muted">{item.label}</p>
                    <p className="mt-1 text-sm font-medium">{item.value}</p>
                  </div>
                ))}
              </div>
            </div>
          </motion.div>
        )}
      </AnimatePresence>
    </footer>
  );
}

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
              className="flex items-center gap-3 rounded-full border border-border/80 bg-white/[0.03] px-3 py-2 text-sm text-muted transition-colors hover:bg-white/[0.06] hover:text-foreground"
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

          <div className="hidden min-w-0 flex-1 items-center justify-center gap-2 xl:flex">
            <ShellBadge>
              <LayoutDashboard className="h-3.5 w-3.5 text-secondary" />
              Dashboard
            </ShellBadge>
            <ShellBadge>
              <Briefcase className="h-3.5 w-3.5 text-secondary" />
              Case A-1042 / Northstar
            </ShellBadge>
            <ShellBadge>
              <Users className="h-3.5 w-3.5 text-secondary" />
              Maya Chen
            </ShellBadge>
          </div>

          <div className="flex items-center gap-2">
            <div className="hidden items-center gap-2 rounded-full border border-border/80 bg-white/[0.03] px-3 py-1.5 text-xs text-muted lg:flex">
              <Globe className="h-3.5 w-3.5 text-secondary" />
              Northstar SOC
              <ChevronDown className="h-3.5 w-3.5" />
            </div>
            <Button variant="ghost" size="icon" className="relative">
              <Bell className="h-4 w-4" />
              <span className="absolute right-2 top-2 h-1.5 w-1.5 rounded-full bg-secondary" />
            </Button>
            <ThemeToggle />
            <div className="flex h-9 w-9 items-center justify-center rounded-full border border-border/70 bg-primary/15 text-sm font-medium text-primary">
              MC
            </div>
          </div>
        </div>

        <div className="flex min-h-0 flex-1 overflow-hidden">
          <div className="flex min-w-0 flex-1 flex-col overflow-hidden">
            {children}
            <ConsolePanel />
          </div>
          <InspectorPanel />
        </div>
      </div>

      <CommandPalette />
      <SidebarSearchTrigger />
    </div>
  );
}