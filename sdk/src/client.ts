import { PluginMetadata, SearchResponse, SecurityReport } from "./types";

export interface PlugforgeClientOptions {
  baseUrl?: string;
  token?: string;
}

export class PlugforgeClient {
  private baseUrl: string;
  private token?: string;

  constructor(options: PlugforgeClientOptions = {}) {
    this.baseUrl = (options.baseUrl || "http://127.0.0.1:8000").replace(/\/$/, "");
    this.token = options.token;
  }

  private async request<T>(path: string, init: RequestInit = {}): Promise<T> {
    const headers: Record<string, string> = {
      Accept: "application/json",
      ...(init.headers as Record<string, string>),
    };
    if (init.body) headers["Content-Type"] = "application/json";
    if (this.token) headers["Authorization"] = "Bearer " + this.token;
    const res = await fetch(this.baseUrl + path, { ...init, headers });
    if (!res.ok) throw new Error("HTTP " + res.status);
    return (await res.json()) as T;
  }

  health(): Promise<{ status: string; version: string }> {
    return this.request("/healthz");
  }

  listPlugins(): Promise<{ total: number; plugins: PluginMetadata[] }> {
    return this.request("/plugins");
  }

  getPlugin(name: string): Promise<PluginMetadata> {
    return this.request("/plugins/" + encodeURIComponent(name));
  }

  search(query = "", category = "", limit = 50): Promise<SearchResponse> {
    const q = new URLSearchParams({ q: query, category, limit: String(limit) });
    return this.request("/search?" + q.toString());
  }

  getSecurity(name: string): Promise<SecurityReport> {
    return this.request("/plugins/" + encodeURIComponent(name) + "/security");
  }

  scan(source: string, name = "adhoc", version = "0.0.0"): Promise<SecurityReport> {
    return this.request("/scan", {
      method: "POST",
      body: JSON.stringify({ source, name, version }),
    });
  }

  publish(plugin: Partial<PluginMetadata> & { entrypoint: string }): Promise<{ ok: boolean }> {
    return this.request("/publish", { method: "POST", body: JSON.stringify(plugin) });
  }
}
