import { PluginMetadata, Stats } from "./types";

export function SecurityBadge({ severity }: { severity?: string }) {
  const s = severity || "none";
  return <span className={"badge " + s}>{s}</span>;
}

export function StatsBar({ stats }: { stats: Stats | null }) {
  return (
    <div className="stats">
      <div className="stat">
        <div className="num">{stats?.plugins ?? "-"}</div>
        <div className="label">插件总数</div>
      </div>
      <div className="stat">
        <div className="num">{stats?.total_releases ?? "-"}</div>
        <div className="label">版本总数</div>
      </div>
      <div className="stat">
        <div className="num">{stats?.categories.length ?? "-"}</div>
        <div className="label">分类数</div>
      </div>
    </div>
  );
}

export function PluginTable({ plugins }: { plugins: PluginMetadata[] }) {
  return (
    <table>
      <thead>
        <tr>
          <th>名称</th>
          <th>版本</th>
          <th>分类</th>
          <th>许可证</th>
          <th>作者</th>
          <th>描述</th>
        </tr>
      </thead>
      <tbody>
        {plugins.map((p) => (
          <tr key={p.name}>
            <td className="name">{p.name}</td>
            <td>v{p.version}</td>
            <td>{p.category}</td>
            <td>{p.license}</td>
            <td>{p.author}</td>
            <td>{p.description}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
