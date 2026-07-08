"use client";

import { motion } from "framer-motion";
import { ArrowRight, Globe } from "lucide-react";
import Link from "next/link";

import { Button } from "@/components/ui/button";

const features = [
  {
    title: "Real investigations",
    description: "Launch analysis on a domain, URL, IP, email, hash, ASN, or CIDR.",
  },
  {
    title: "Live cases and evidence",
    description: "Track investigations, evidence, and case status from the platform.",
  },
  {
    title: "Collector-driven workflow",
    description: "Use the available collectors and live dashboard data as the source of truth.",
  },
  {
    title: "Accessible platform",
    description: "Designed for analysts and operators without relying on demo content or sample records.",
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
          <div className="rounded-2xl border border-border bg-card p-8 text-left shadow-[0_24px_80px_rgba(0,0,0,0.18)]">
            <div className="flex items-center gap-3">
              <Globe className="h-5 w-5 text-muted" />
              <p className="text-sm font-medium text-muted">No sample target loaded</p>
            </div>
            <p className="mt-4 text-sm text-muted">
              Launch an investigation to work with your own target data and see the live evidence flow.
            </p>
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
              <h3 className="text-base font-semibold">{feature.title}</h3>
              <p className="mt-2 text-sm text-muted">{feature.description}</p>
            </motion.div>
          ))}
        </div>
      </section>
    </div>
  );
}
