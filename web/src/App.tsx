import { useEffect, useState } from "react";
import { PluginMetadata, Stats } from "./types";
import { fetchPlugins, fetchSearch, fetchStats } from "./api";
import { SecurityBadge, PluginTable, StatsBar } from "./components";

export default function App() {
  const [plugins, setPlugins] = useState<PluginMetadata[]>([]);
  const [stats, setStats] = useState<Stats | null>(null);
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchStats().then(setStats).catch(() => setStats(null));
    fetchPlugins()
      .then((r) => setPlugins(r.plugins))
      .catch(() => setPlugins([]))
      .finally(() => setLoading(false));
  }, []);

  useEffect(() => {
    if (!query.trim()) {
      fetchPlugins().then((r) => setPlugins(r.plugins)).catch(() => {});
      return;
    }
    const t = setTimeout(() => {
      fetchSearch(query)
        .then((r) => setPlugins(r.results))
        .catch(() => {});
    }, 200);
    return () => clearTimeout(t);
  }, [query]);

  return (
    <div className="app">
      <header>
        <h1>plugforge</h1>
        <span className="sub">AI Agent 插件治理与供应链安全控制台</span>
      </header>
      <StatsBar stats={stats} />
      <input
        className="search"
        placeholder="搜索插件（名称 / 描述 / 标签 / 分类）..."
        value={query}
        onChange={(e) => setQuery(e.target.value)}
      />
      {loading ? (
        <div className="empty">加载中...</div>
      ) : plugins.length === 0 ? (
        <div className="empty">暂无插件</div>
      ) : (
        <PluginTable plugins={plugins} />
      )}
    </div>
  );
}

export { SecurityBadge };
