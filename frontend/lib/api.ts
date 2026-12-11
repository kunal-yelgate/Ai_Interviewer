export const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1";

function guestId() {
  if (typeof window === "undefined") return "server";
  let id = localStorage.getItem("aii_guest_id");
  if (!id) {
    id = crypto.randomUUID();
    localStorage.setItem("aii_guest_id", id);
  }
  return id;
}

export async function api<T>(path: string, options: RequestInit = {}): Promise<T> {
  const token = typeof window !== "undefined" ? localStorage.getItem("aii_token") : null;
  const headers = new Headers(options.headers);
  headers.set("X-Guest-ID", guestId());
  if (token) headers.set("Authorization", `Bearer ${token}`);
  if (!(options.body instanceof FormData) && !headers.has("Content-Type")) {
    headers.set("Content-Type", "application/json");
  }
  const response = await fetch(`${API_URL}${path}`, { ...options, headers });
  const data = await response.json().catch(() => ({}));
  if (!response.ok) throw new Error(data.detail || "Request failed");
  return data as T;
}
