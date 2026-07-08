export type TargetType =
  | "DOMAIN"
  | "URL"
  | "IP"
  | "EMAIL"
  | "HASH"
  | "ASN"
  | "CIDR";

export type CaseStatus =
  | "OPEN"
  | "IN_PROGRESS"
  | "UNDER_REVIEW"
  | "CLOSED"
  | "ARCHIVED";

export type CasePriority = "LOW" | "MEDIUM" | "HIGH" | "CRITICAL";

export type InvestigationStatus =
  | "QUEUED"
  | "RUNNING"
  | "CORRELATING"
  | "ANALYZING"
  | "COMPLETED"
  | "FAILED"
  | "CANCELLED";

export type Role = "OWNER" | "ADMIN" | "INVESTIGATOR" | "ANALYST" | "VIEWER";

export type RiskLevel = "INFO" | "LOW" | "MEDIUM" | "HIGH" | "CRITICAL";

export type EvidenceType =
  | "DNS_RECORD"
  | "WHOIS"
  | "SSL_CERT"
  | "HTTP_RESPONSE"
  | "SCREENSHOT"
  | "SUBDOMAIN"
  | "IP_RESOLUTION"
  | "TECHNOLOGY"
  | "THREAT_INTEL"
  | "VULNERABILITY"
  | "PORT_SCAN"
  | "BANNER"
  | "RAW_JSON"
  | "RAW_TEXT"
  | "OTHER";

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
  createdAt?: string;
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

export function detectTargetType(target: string): TargetType {
  const trimmed = target.trim();
  if (/^https?:\/\/.+/i.test(trimmed)) return "URL";
  if (/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(trimmed)) return "EMAIL";
  if (/^(?:(?:25[0-5]|2[0-4]\d|[01]?\d\d?)\.){3}(?:25[0-5]|2[0-4]\d|[01]?\d\d?)$/.test(trimmed))
    return "IP";
  if (/^[a-fA-F0-9]{32,64}$/.test(trimmed)) return "HASH";
  if (/^AS\d+$/i.test(trimmed)) return "ASN";
  return "DOMAIN";
}
