import { z } from "zod";

// ── Target Types ──────────────────────────────────────────

export const TargetTypeSchema = z.enum([
  "DOMAIN",
  "URL",
  "IP",
  "EMAIL",
  "HASH",
  "ASN",
  "CIDR",
]);
export type TargetType = z.infer<typeof TargetTypeSchema>;

export const CaseStatusSchema = z.enum([
  "OPEN",
  "IN_PROGRESS",
  "UNDER_REVIEW",
  "CLOSED",
  "ARCHIVED",
]);
export type CaseStatus = z.infer<typeof CaseStatusSchema>;

export const CasePrioritySchema = z.enum([
  "LOW",
  "MEDIUM",
  "HIGH",
  "CRITICAL",
]);
export type CasePriority = z.infer<typeof CasePrioritySchema>;

export const InvestigationStatusSchema = z.enum([
  "QUEUED",
  "RUNNING",
  "CORRELATING",
  "ANALYZING",
  "COMPLETED",
  "FAILED",
  "CANCELLED",
]);
export type InvestigationStatus = z.infer<typeof InvestigationStatusSchema>;

export const RoleSchema = z.enum([
  "OWNER",
  "ADMIN",
  "INVESTIGATOR",
  "ANALYST",
  "VIEWER",
]);
export type Role = z.infer<typeof RoleSchema>;

export const RiskLevelSchema = z.enum([
  "INFO",
  "LOW",
  "MEDIUM",
  "HIGH",
  "CRITICAL",
]);
export type RiskLevel = z.infer<typeof RiskLevelSchema>;

export const EvidenceTypeSchema = z.enum([
  "DNS_RECORD",
  "WHOIS",
  "SSL_CERT",
  "HTTP_RESPONSE",
  "SCREENSHOT",
  "SUBDOMAIN",
  "IP_RESOLUTION",
  "TECHNOLOGY",
  "THREAT_INTEL",
  "VULNERABILITY",
  "PORT_SCAN",
  "BANNER",
  "RAW_JSON",
  "RAW_TEXT",
  "OTHER",
]);
export type EvidenceType = z.infer<typeof EvidenceTypeSchema>;

// ── API Schemas ───────────────────────────────────────────

export const CreateCaseSchema = z.object({
  title: z.string().min(1).max(200),
  description: z.string().max(5000).optional(),
  priority: CasePrioritySchema.default("MEDIUM"),
  tags: z.array(z.string()).default([]),
  isPrivate: z.boolean().default(false),
});
export type CreateCaseInput = z.infer<typeof CreateCaseSchema>;

export const CreateInvestigationSchema = z.object({
  caseId: z.string().cuid(),
  target: z.string().min(1).max(2048),
  targetType: TargetTypeSchema.optional(),
});
export type CreateInvestigationInput = z.infer<typeof CreateInvestigationSchema>;

export const PaginationSchema = z.object({
  page: z.coerce.number().int().min(1).default(1),
  limit: z.coerce.number().int().min(1).max(100).default(20),
});
export type PaginationInput = z.infer<typeof PaginationSchema>;

// ── Response Types ────────────────────────────────────────

export interface PaginatedResponse<T> {
  data: T[];
  meta: {
    page: number;
    limit: number;
    total: number;
    totalPages: number;
  };
}

export interface Case {
  id: string;
  organizationId: string;
  title: string;
  description: string | null;
  status: CaseStatus;
  priority: CasePriority;
  tags: string[];
  isPrivate: boolean;
  createdById: string;
  assignedToId: string | null;
  createdAt: string;
  updatedAt: string;
  closedAt: string | null;
  investigationCount?: number;
}

export interface Investigation {
  id: string;
  organizationId: string;
  caseId: string;
  target: string;
  targetType: TargetType;
  normalizedTarget: string;
  status: InvestigationStatus;
  riskLevel: RiskLevel;
  riskScore: number;
  summary: string | null;
  startedAt: string | null;
  completedAt: string | null;
  createdById: string;
  createdAt: string;
  updatedAt: string;
  evidenceCount?: number;
}

export interface Evidence {
  id: string;
  investigationId: string;
  type: EvidenceType;
  source: string;
  title: string;
  data: Record<string, unknown>;
  sha256: string;
  collectedAt: string;
  createdAt: string;
}

export interface CollectorInfo {
  id: string;
  name: string;
  description: string;
  category: string;
  targetTypes: TargetType[];
  version: string;
  enabled: boolean;
}

export interface DashboardStats {
  totalCases: number;
  activeInvestigations: number;
  evidenceCollected: number;
  highRiskTargets: number;
  recentInvestigations: Investigation[];
}

export interface ApiError {
  error: string;
  message: string;
  statusCode: number;
}

// ── Target Detection ──────────────────────────────────────

const DOMAIN_REGEX =
  /^(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)+[a-zA-Z]{2,}$/;
const IP_REGEX =
  /^(?:(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\.){3}(?:25[0-5]|2[0-4]\d|[01]?\d\d?)$/;
const URL_REGEX = /^https?:\/\/.+/i;
const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const HASH_REGEX = /^[a-fA-F0-9]{32,64}$/;

export function detectTargetType(target: string): TargetType {
  const trimmed = target.trim();

  if (URL_REGEX.test(trimmed)) return "URL";
  if (EMAIL_REGEX.test(trimmed)) return "EMAIL";
  if (IP_REGEX.test(trimmed)) return "IP";
  if (HASH_REGEX.test(trimmed)) return "HASH";
  if (trimmed.startsWith("AS") && /^AS\d+$/i.test(trimmed)) return "ASN";
  if (trimmed.includes("/") && IP_REGEX.test(trimmed.split("/")[0]))
    return "CIDR";

  const domainCandidate = trimmed.replace(/^www\./, "").split("/")[0];
  if (DOMAIN_REGEX.test(domainCandidate)) return "DOMAIN";

  return "DOMAIN";
}

export function normalizeTarget(target: string, type: TargetType): string {
  const trimmed = target.trim().toLowerCase();

  switch (type) {
    case "URL":
      try {
        const url = new URL(trimmed);
        return url.href;
      } catch {
        return trimmed;
      }
    case "DOMAIN":
      return trimmed.replace(/^www\./, "").split("/")[0];
    case "EMAIL":
      return trimmed;
    case "IP":
    case "HASH":
    case "ASN":
    case "CIDR":
      return trimmed;
    default:
      return trimmed;
  }
}
