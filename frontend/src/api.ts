export interface Competition {
  id: number;
  name: string;
  level: string;
  location: string;
  date: string | null;
  results_published: boolean;
}

export interface Session {
  authenticated: boolean;
  user: {
    id: number;
    username: string;
    role: string;
  } | null;
}

export interface ApiError {
  error?: {
    message?: string;
  };
}

export async function getJson<T>(path: string, signal?: AbortSignal): Promise<T> {
  const response = await fetch(path, {
    headers: { Accept: "application/json" },
    credentials: "same-origin",
    signal,
  });

  if (!response.ok) {
    const body = (await response.json().catch(() => null)) as ApiError | null;
    throw new Error(body?.error?.message ?? `Request failed (${response.status})`);
  }

  return (await response.json()) as T;
}
