import type {
  Case,
  CollectorInfo,
  DashboardStats,
  Evidence,
  Investigation,
  PaginatedResponse,
} from "@/types";

import { api } from "@/lib/api-client";

function toPaginated<T>(
  response: Awaited<ReturnType<typeof api.get<T[]>>>,
  fallbackPage: number,
  fallbackLimit: number
): PaginatedResponse<T> {
  const meta = response.meta ?? {};
  return {
    data: (response.data ?? []) as T[],
    meta: {
      page: meta.page ?? fallbackPage,
      limit: meta.limit ?? fallbackLimit,
      total: meta.total ?? (response.data?.length ?? 0),
      totalPages: meta.totalPages ?? 1,
    },
  };
}

export const casesService = {
  list: async (page = 1, limit = 20): Promise<PaginatedResponse<Case>> => {
    const response = await api.get<Case[]>("/api/v1/cases", { page, limit });
    return toPaginated(response, page, limit);
  },

  get: async (id: string): Promise<Case> => {
    const response = await api.get<Case>(`/api/v1/cases/${id}`);
    return response.data;
  },

  create: async (payload: {
    title: string;
    description?: string;
    priority?: string;
    tags?: string[];
    isPrivate?: boolean;
  }): Promise<Case> => {
    const response = await api.post<Case>("/api/v1/cases", payload);
    return response.data;
  },
};

export const investigationsService = {
  list: async (params?: {
    caseId?: string;
    page?: number;
    limit?: number;
  }): Promise<PaginatedResponse<Investigation>> => {
    const page = params?.page ?? 1;
    const limit = params?.limit ?? 20;
    const response = await api.get<Investigation[]>("/api/v1/investigations", {
      caseId: params?.caseId,
      page,
      limit,
    });
    return toPaginated(response, page, limit);
  },

  get: async (id: string): Promise<Investigation> => {
    const response = await api.get<Investigation>(`/api/v1/investigations/${id}`);
    return response.data;
  },

  create: async (payload: {
    caseId: string;
    target: string;
    targetType?: string;
  }): Promise<Investigation> => {
    const response = await api.post<Investigation>(
      "/api/v1/investigations",
      payload,
      120000
    );
    return response.data;
  },

  getEvidence: async (id: string): Promise<Evidence[]> => {
    const response = await api.get<Evidence[]>(
      `/api/v1/investigations/${id}/evidence`
    );
    return response.data ?? [];
  },
};

export const dashboardService = {
  getStats: async (): Promise<DashboardStats> => {
    const response = await api.get<DashboardStats>("/api/v1/dashboard/stats");
    return response.data;
  },

  getCollectors: async (): Promise<CollectorInfo[]> => {
    const response = await api.get<CollectorInfo[]>("/api/v1/dashboard/collectors");
    return response.data ?? [];
  },
};
