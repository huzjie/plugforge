import { PluginMetadata, Stats } from "./types";

const BASE = "";

async function get<T>(path: string): Promise<T> {
  const res = await fetch(BASE + path, { headers: { Accept: "application/json" } });
  if (!res.ok) throw new Error("HTTP " + res.status);
  return res.json();
}

export async function fetchPlugins(): Promise<{ total: number; plugins: PluginMetadata[] }> {
  return get("/plugins");
}

export async function fetchSearch(q: string): Promise<{ total: number; results: PluginMetadata[] }> {
  return get("/search?q=" + encodeURIComponent(q));
}

export async function fetchStats(): Promise<Stats> {
  return get("/stats");
}
