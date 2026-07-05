"use client";

import { motion } from "framer-motion";
import {
  ArrowRight,
  Globe,
  Network,
  Radar,
  Shield,
  Sparkles,
  Zap,
} from "lucide-react";
import Link from "next/link";

import { Button } from "@/components/ui/button";

const features = [
  {
    icon: Radar,
    title: "One-Click Investigation",
    description:
      "Enter any domain, URL, IP, or email. Atlas orchestrates dozens of collectors automatically.",
  },
  {
    icon: Network,
    title: "Relationship Graph",
    description:
      "Visualize connections between domains, IPs, certificates, and threat actors in real-time.",
  },
  {
    icon: Shield,
    title: "Evidence Management",
    description:
      "Every artifact timestamped, hashed, and chain-of-custody ready for forensic analysis.",
  },
  {
    icon: Sparkles,
    title: "AI Analysis",
    description:
      "Automated risk scoring, correlation, and executive summaries powered by intelligence engines.",
  },
];

export default function LandingPage() {
  return (
    <div className="relative min-h-screen overflow-hidden particle-bg grid-bg">
      <div className="absolute inset-0 bg-gradient-to-b from-transparent via-background/50 to-background" />

      <nav className="relative z-10 flex items-center justify-between px-8 py-6">
        <div className="flex items-center gap-3">
          <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-primary glow-primary">
            <Globe className="h-5 w-5 text-white" />
          </div>
          <span className="text-lg font-semibold tracking-tight">Atlas</span>
        </div>
        <div className="flex items-center gap-3">
          <Button variant="ghost" asChild>
            <Link href="/login">Sign in</Link>
          </Button>
          <Button asChild>
            <Link href="/dashboard">Launch Platform</Link>
          </Button>
        </div>
      </nav>

      <main className="relative z-10 mx-auto max-w-5xl px-8 pt-24 pb-32 text-center">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.6 }}
        >
          <div className="mb-6 inline-flex items-center gap-2 rounded-full border border-border bg-white/[0.04] px-4 py-1.5 text-xs text-muted">
            <Zap className="h-3 w-3 text-secondary" />
            Enterprise Website Intelligence Platform
          </div>

          <h1 className="text-5xl font-bold tracking-tight sm:text-6xl">
            <span className="text-gradient">Investigate anything.</span>
            <br />
            <span className="text-gradient-primary">Know everything.</span>
          </h1>

          <p className="mx-auto mt-6 max-w-2xl text-lg text-muted">
            Atlas combines OSINT, technical intelligence, threat analysis, and
            relationship mapping into one unified investigation workspace.
          </p>

          <div className="mt-10 flex items-center justify-center gap-4">
            <Button size="lg" asChild className="glow-primary">
              <Link href="/investigate">
                Start Investigation
                <ArrowRight className="h-4 w-4" />
              </Link>
            </Button>
            <Button size="lg" variant="secondary" asChild>
              <Link href="/dashboard">View Dashboard</Link>
            </Button>
          </div>
        </motion.div>

        <motion.div
          initial={{ opacity: 0, y: 40 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.8, delay: 0.3 }}
          className="mx-auto mt-20 max-w-3xl"
        >
          <div className="glass rounded-2xl p-1 glow-secondary">
            <div className="rounded-xl bg-card p-6">
              <div className="flex items-center gap-3 rounded-lg border border-border bg-white/[0.02] px-4 py-3">
                <Globe className="h-5 w-5 text-muted" />
                <span className="font-mono text-sm text-muted">
                  example.com
                </span>
                <div className="ml-auto flex items-center gap-2">
                  <span className="rounded-md bg-success/10 px-2 py-0.5 text-xs text-success">
                    47 evidence items
                  </span>
                  <span className="rounded-md bg-warning/10 px-2 py-0.5 text-xs text-warning">
                    Medium Risk
                  </span>
                </div>
              </div>
              <div className="mt-4 grid grid-cols-3 gap-3">
                {[
                  { label: "DNS", progress: 92 },
                  { label: "WHOIS", progress: 78 },
                  { label: "HTTP", progress: 85 },
                  { label: "SSL", progress: 67 },
                  { label: "Tech Stack", progress: 71 },
                  { label: "Subdomains", progress: 88 },
                ].map((item) => (
                  <div
                    key={item.label}
                    className="rounded-lg border border-border bg-white/[0.02] px-3 py-2 text-left"
                  >
                    <div className="text-xs text-muted">{item.label}</div>
                    <div className="mt-1 h-1.5 w-full rounded-full bg-white/[0.06]">
                      <div
                        className="h-full rounded-full bg-primary"
                        style={{ width: `${item.progress}%` }}
                      />
                    </div>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </motion.div>
      </main>

      <section className="relative z-10 mx-auto max-w-5xl px-8 pb-32">
        <div className="grid gap-6 sm:grid-cols-2">
          {features.map((feature, i) => (
            <motion.div
              key={feature.title}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.5 + i * 0.1 }}
              className="group rounded-xl border border-border bg-card p-6 transition-all duration-300 hover:border-primary/30 hover:bg-white/[0.02]"
            >
              <div className="mb-4 flex h-10 w-10 items-center justify-center rounded-lg bg-primary/10 transition-colors group-hover:bg-primary/20">
                <feature.icon className="h-5 w-5 text-primary" />
              </div>
              <h3 className="text-base font-semibold">{feature.title}</h3>
              <p className="mt-2 text-sm text-muted">{feature.description}</p>
            </motion.div>
          ))}
        </div>
      </section>
    </div>
  );
}
