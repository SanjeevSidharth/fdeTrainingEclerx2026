import type { TradeBreak, TriageResult } from './types';

const BASE = import.meta.env.VITE_API_BASE_URL ?? '';

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const resp = await fetch(`${BASE}${path}`, {
    headers: { 'Content-Type': 'application/json' },
    ...init,
  });
  if (!resp.ok) throw new Error(`${init?.method ?? 'GET'} ${path} failed: ${resp.status}`);
  return resp.json() as Promise<T>;
}

export const api = {
  health: () => request<{ status: string; version: string }>('/api/health'),
  triage: (brk: TradeBreak) =>
    request<TriageResult>('/api/breaks/triage', { method: 'POST', body: JSON.stringify(brk) }),
};
