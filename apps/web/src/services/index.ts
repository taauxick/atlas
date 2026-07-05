import type {
  Case,
  CollectorInfo,
  DashboardStats,
  Evidence,
  Investigation,
  PaginatedResponse,
} from "@/types";

import { api } from "@/lib/api-client";

export const casesService = {
  list: (page = 1, limit = 20) =>
    api.get<PaginatedResponse<Case>>("/api/v1/cases", { page, limit }),

  get: (id: string) => api.get<Case>(`/api/v1/cases/${id}`),

  create: (data: {
    title: string;
    description?: string;
    priority?: string;
    tags?: string[];
    isPrivate?: boolean;
  }) => api.post<Case>("/api/v1/cases", data),
};

export const investigationsService = {
  list: (params?: { caseId?: string; page?: number; limit?: number }) =>
    api.get<PaginatedResponse<Investigation>>("/api/v1/investigations", {
      caseId: params?.caseId,
      page: params?.page ?? 1,
      limit: params?.limit ?? 20,
    }),

  get: (id: string) =>
    api.get<Investigation>(`/api/v1/investigations/${id}`),

  create: (data: { caseId: string; target: string; targetType?: string }) =>
    api.post<Investigation>("/api/v1/investigations", data),

  getEvidence: (id: string) =>
    api.get<{ data: Evidence[] }>(`/api/v1/investigations/${id}/evidence`),
};

export const dashboardService = {
  getStats: () => api.get<DashboardStats>("/api/v1/dashboard/stats"),

  getCollectors: () =>
    api.get<{ data: CollectorInfo[] }>("/api/v1/dashboard/collectors"),
};
