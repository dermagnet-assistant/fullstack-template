const API_BASE = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";

interface Envelope<T> {
  data: T;
  meta?: Record<string, unknown>;
  error: { code: string; message: string } | null;
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json", ...init?.headers },
    ...init,
  });
  if (!res.ok) {
    const text = await res.text().catch(() => res.statusText);
    throw new Error(`API ${res.status}: ${text}`);
  }
  if (res.status === 204) return undefined as T;
  const json: Envelope<T> = await res.json();
  if (json.error) throw new Error(`${json.error.code}: ${json.error.message}`);
  return json.data;
}

// --- Devices ---
import type { Device } from "@/types";

export async function fetchDevices(page = 1, size = 20) {
  return request<Device[]>(`/devices?page=${page}&size=${size}`);
}

export async function fetchDevice(id: number) {
  return request<Device>(`/devices/${id}`);
}

export async function createDevice(data: { name: string; device_type: string; location?: string | null }) {
  return request<Device>("/devices", { method: "POST", body: JSON.stringify(data) });
}

export async function updateDevice(id: number, data: Partial<{ name: string; device_type: string; status: string; location: string | null }>) {
  return request<Device>(`/devices/${id}`, { method: "PUT", body: JSON.stringify(data) });
}

export async function deleteDevice(id: number) {
  return request<void>(`/devices/${id}`, { method: "DELETE" });
}

export async function fetchHealth() {
  const res = await fetch(`${API_BASE}/health`);
  return res.json();
}
