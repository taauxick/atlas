const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export interface StandardResponse<T> {
  success: boolean;
  message: string;
  data: T;
  errors?: Array<{ code?: string; message: string; field?: string }> | null;
  meta?: {
    page?: number;
    limit?: number;
    total?: number;
    totalPages?: number;
  } | null;
}

export class ApiClientError extends Error {
  constructor(
    message: string,
    public statusCode: number,
    public error: string,
    public errors?: Array<{ code?: string; message: string; field?: string }>
  ) {
    super(message);
    this.name = "ApiClientError";
  }
}

interface RequestOptions extends RequestInit {
  params?: Record<string, string | number | undefined>;
  timeoutMs?: number;
}

async function request<T>(
  path: string,
  options: RequestOptions = {}
): Promise<StandardResponse<T>> {
  const { params, headers, timeoutMs = 30000, ...init } = options;

  const url = new URL(`${API_URL}${path}`);
  if (params) {
    Object.entries(params).forEach(([key, value]) => {
      if (value !== undefined) url.searchParams.set(key, String(value));
    });
  }

  const response = await fetch(url.toString(), {
    ...init,
    signal: AbortSignal.timeout(timeoutMs),
    headers: {
      "Content-Type": "application/json",
      "X-Organization-Id": "org_default",
      "X-User-Id": "user_default",
      ...headers,
    },
  });

  const body = (await response.json().catch(() => ({}))) as StandardResponse<T>;

  if (!response.ok || body.success === false) {
    throw new ApiClientError(
      body.message ?? response.statusText,
      response.status,
      body.errors?.[0]?.code ?? "unknown_error",
      body.errors ?? undefined
    );
  }

  return body;
}

export const api = {
  get: <T>(path: string, params?: Record<string, string | number | undefined>) =>
    request<T>(path, { params }),

  post: <T>(path: string, body?: unknown, timeoutMs?: number) =>
    request<T>(path, { method: "POST", body: JSON.stringify(body), timeoutMs }),
};

export { API_URL };
