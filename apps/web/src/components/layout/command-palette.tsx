"use client";

import { Command } from "cmdk";
import { AnimatePresence, motion } from "framer-motion";
import {
  Activity,
  Briefcase,
  FileText,
  Globe,
  LayoutDashboard,
  Network,
  Radar,
  Search,
  Settings,
  Shield,
} from "lucide-react";
import { useRouter } from "next/navigation";
import { useCallback, useEffect, useState } from "react";

import { cn } from "@/lib/utils";

const pages = [
  { name: "Dashboard", href: "/dashboard", icon: LayoutDashboard },
  { name: "Cases", href: "/cases", icon: Briefcase },
  { name: "Investigations", href: "/investigations", icon: Radar },
  { name: "New Case", href: "/cases/new", icon: Briefcase },
  { name: "New Investigation", href: "/investigate", icon: Radar },
  { name: "Relationship Graph", href: "/graph", icon: Network },
  { name: "Collectors", href: "/collectors", icon: Activity },
  { name: "Threat Intel", href: "/threat-intel", icon: Shield },
  { name: "Settings", href: "/settings", icon: Settings },
  { name: "Evidence Review", href: "/investigations", icon: FileText },
  { name: "Search Domain", href: "/investigate", icon: Globe },
];

export function CommandPalette() {
  const [open, setOpen] = useState(false);
  const router = useRouter();

  useEffect(() => {
    const down = (e: KeyboardEvent) => {
      if (e.key === "k" && (e.metaKey || e.ctrlKey)) {
        e.preventDefault();
        setOpen((prev) => !prev);
      }
    };
    document.addEventListener("keydown", down);
    return () => document.removeEventListener("keydown", down);
  }, []);

  const navigate = useCallback(
    (href: string) => {
      setOpen(false);
      router.push(href);
    },
    [router]
  );

  return (
    <AnimatePresence>
      {open && (
        <>
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 z-50 bg-black/60 backdrop-blur-sm"
            onClick={() => setOpen(false)}
          />
          <motion.div
            initial={{ opacity: 0, scale: 0.96, y: -8 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.96, y: -8 }}
            transition={{ duration: 0.15 }}
            className="fixed left-1/2 top-[20%] z-50 w-full max-w-lg -translate-x-1/2"
          >
            <Command
              className="overflow-hidden rounded-xl border border-border/70 bg-card/95 shadow-[0_24px_80px_rgba(0,0,0,0.5)] backdrop-blur-2xl"
              label="Command palette"
            >
              <div className="flex items-center gap-2 border-b border-border/70 px-4">
                <Search className="h-4 w-4 text-muted" />
                <Command.Input
                  placeholder="Search pages, cases, investigations..."
                  className="flex h-12 w-full bg-transparent text-sm outline-none placeholder:text-muted"
                />
                <kbd className="rounded border border-border/70 bg-white/[0.04] px-1.5 py-0.5 font-mono text-[10px] text-muted">
                  ESC
                </kbd>
              </div>
              <Command.List className="max-h-72 overflow-y-auto p-2">
                <Command.Empty className="py-6 text-center text-sm text-muted">
                  No results found.
                </Command.Empty>
                <Command.Group heading="Navigation" className="[&_[cmdk-group-heading]]:px-2 [&_[cmdk-group-heading]]:py-1.5 [&_[cmdk-group-heading]]:text-xs [&_[cmdk-group-heading]]:font-medium [&_[cmdk-group-heading]]:text-muted">
                  {pages.map((page) => (
                    <Command.Item
                      key={`${page.href}-${page.name}`}
                      value={page.name}
                      onSelect={() => navigate(page.href)}
                      className={cn(
                        "flex cursor-pointer items-center gap-3 rounded-lg px-3 py-2 text-sm",
                        "aria-selected:bg-primary/10 aria-selected:text-primary"
                      )}
                    >
                      <page.icon className="h-4 w-4" />
                      {page.name}
                    </Command.Item>
                  ))}
                </Command.Group>
              </Command.List>
            </Command>
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
}
