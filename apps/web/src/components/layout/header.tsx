"use client";

import { Bell, Plus } from "lucide-react";
import Link from "next/link";

import { Button } from "@/components/ui/button";

interface HeaderProps {
  title: string;
  description?: string;
  action?: {
    label: string;
    href: string;
  };
}

export function Header({ title, description, action }: HeaderProps) {
  return (
    <header className="flex h-14 shrink-0 items-center justify-between border-b border-border px-6">
      <div>
        <h1 className="text-sm font-semibold tracking-tight">{title}</h1>
        {description && (
          <p className="text-xs text-muted">{description}</p>
        )}
      </div>
      <div className="flex items-center gap-2">
        {action && (
          <Button size="sm" asChild>
            <Link href={action.href}>
              <Plus className="h-3.5 w-3.5" />
              {action.label}
            </Link>
          </Button>
        )}
        <Button variant="ghost" size="icon" className="relative">
          <Bell className="h-4 w-4" />
          <span className="absolute right-2 top-2 h-1.5 w-1.5 rounded-full bg-secondary" />
        </Button>
        <div className="ml-1 flex h-8 w-8 items-center justify-center rounded-full bg-primary/20 text-xs font-medium text-primary">
          A
        </div>
      </div>
    </header>
  );
}
