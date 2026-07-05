"use client";

import { motion } from "framer-motion";
import {
  Activity,
  Briefcase,
  ChevronLeft,
  ChevronRight,
  FileText,
  Globe,
  LayoutDashboard,
  Network,
  Radar,
  Search,
  Settings,
  Server,
  Shield,
  Users,
} from "lucide-react";
import Link from "next/link";
import { usePathname } from "next/navigation";

import { ThemeToggle } from "@/components/layout/theme-toggle";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import { useSidebarStore } from "@/stores/sidebar";

const navigation = [
  { name: "Dashboard", href: "/dashboard", icon: LayoutDashboard },
  { name: "Investigations", href: "/investigations", icon: Radar },
  { name: "Cases", href: "/cases", icon: Briefcase },
  { name: "Evidence", href: null, icon: FileText },
  { name: "Threat Intelligence", href: "/threat-intel", icon: Shield },
  { name: "Relationship Graph", href: "/graph", icon: Network },
  { name: "Monitoring", href: null, icon: Server },
  { name: "Collectors", href: "/collectors", icon: Activity },
  { name: "Reports", href: null, icon: FileText },
  { name: "Organizations", href: null, icon: Users },
  { name: "Settings", href: "/settings", icon: Settings },
  { name: "Help", href: null, icon: Search },
];

export function Sidebar() {
  const pathname = usePathname();
  const { collapsed, toggle } = useSidebarStore();

  return (
    <motion.aside
      initial={false}
      animate={{ width: collapsed ? 64 : 240 }}
      transition={{ duration: 0.2, ease: "easeInOut" }}
      className="relative flex h-full flex-col border-r border-border/70 bg-card/40 backdrop-blur-2xl"
    >
      <div className="flex h-16 items-center gap-3 border-b border-border/70 px-4">
        <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-primary glow-primary">
          <Globe className="h-4 w-4 text-white" />
        </div>
        {!collapsed && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="flex flex-col"
          >
            <span className="text-sm font-semibold tracking-tight">Atlas</span>
            <span className="text-[10px] text-muted">Enterprise intelligence workspace</span>
          </motion.div>
        )}
      </div>

      <div className="border-b border-border/70 px-2 py-2">
        {!collapsed && <SidebarSearchTrigger />}
      </div>

      <nav className="flex-1 space-y-1 p-2">
        {navigation.map((item) => {
          const isActive = item.href
            ? pathname === item.href || pathname.startsWith(`${item.href}/`)
            : false;

          if (!item.href) {
            return (
              <div
                key={item.name}
                className="group flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium text-muted/70"
                title="Coming soon"
              >
                <item.icon className="h-4 w-4 shrink-0 text-muted/60" />
                {!collapsed && (
                  <>
                    <span>{item.name}</span>
                    <Badge variant="muted" className="ml-auto">
                      Soon
                    </Badge>
                  </>
                )}
              </div>
            );
          }

          return (
            <Link
              key={item.name}
              href={item.href}
              className={cn(
                "group flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium transition-all duration-200",
                isActive
                  ? "bg-primary/10 text-primary"
                  : "text-muted hover:bg-white/[0.04] hover:text-foreground"
              )}
            >
              <item.icon
                className={cn(
                  "h-4 w-4 shrink-0",
                  isActive ? "text-primary" : "text-muted group-hover:text-foreground"
                )}
              />
              {!collapsed && <span>{item.name}</span>}
              {isActive && !collapsed && (
                <motion.div
                  layoutId="sidebar-active"
                  className="ml-auto h-1.5 w-1.5 rounded-full bg-primary"
                />
              )}
            </Link>
          );
        })}
      </nav>

      <div className="space-y-3 border-t border-border/70 p-3">
        {!collapsed && (
          <div className="rounded-xl border border-border/70 bg-white/[0.03] p-3">
            <p className="text-[10px] uppercase tracking-[0.2em] text-muted">Workspace</p>
            <div className="mt-2 flex items-center justify-between gap-2">
              <div>
                <p className="text-sm font-medium">Northstar SOC</p>
                <p className="text-xs text-muted">42 analysts · 3 active cases</p>
              </div>
              <Button size="sm" variant="secondary" className="h-8 px-3">
                Switch
              </Button>
            </div>
          </div>
        )}

        <div className="flex items-center gap-2">
          <ThemeToggle />
          {!collapsed && (
            <div className="flex min-w-0 flex-1 items-center gap-2 rounded-lg border border-border/70 bg-white/[0.03] px-3 py-2 text-xs text-muted">
              <div className="flex h-6 w-6 items-center justify-center rounded-full bg-primary/15 text-[10px] font-semibold text-primary">
                MC
              </div>
              <div className="min-w-0">
                <p className="truncate text-sm text-foreground">Maya Chen</p>
                <p className="truncate text-[11px] text-muted">Lead Analyst</p>
              </div>
            </div>
          )}
        </div>

        {!collapsed && (
          <Link
            href="/settings"
            className="flex items-center gap-3 rounded-lg px-3 py-2 text-sm font-medium text-muted transition-colors hover:bg-white/[0.04] hover:text-foreground"
          >
            <Settings className="h-4 w-4 shrink-0" />
            <span>Settings</span>
          </Link>
        )}
      </div>

      <button
        onClick={toggle}
        className="absolute -right-3 top-20 flex h-6 w-6 items-center justify-center rounded-full border border-border bg-card text-muted transition-colors hover:text-foreground"
        aria-label={collapsed ? "Expand sidebar" : "Collapse sidebar"}
      >
        {collapsed ? (
          <ChevronRight className="h-3 w-3" />
        ) : (
          <ChevronLeft className="h-3 w-3" />
        )}
      </button>
    </motion.aside>
  );
}

export function SidebarSearchTrigger() {
  const { collapsed } = useSidebarStore();
  if (collapsed) return null;

  return (
    <button
      onClick={() => {
        document.dispatchEvent(
          new KeyboardEvent("keydown", { key: "k", metaKey: true })
        );
      }}
      className="mx-2 mb-2 flex items-center gap-2 rounded-lg border border-border bg-white/[0.02] px-3 py-2 text-xs text-muted transition-colors hover:bg-white/[0.04] hover:text-foreground"
    >
      <Search className="h-3.5 w-3.5" />
      <span>Search...</span>
      <kbd className="ml-auto rounded border border-border bg-white/[0.04] px-1.5 py-0.5 font-mono text-[10px]">
        ⌘K
      </kbd>
    </button>
  );
}
