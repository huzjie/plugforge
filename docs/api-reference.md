# REST API 参考

| Method | Path | 说明 |
| --- | --- | --- |
| GET | `/healthz` | 存活探针 |
| GET | `/readyz` | 就绪探针 |
| GET | `/version` | 版本 |
| GET | `/plugins` | 插件列表 |
| GET | `/plugins/{name}` | 插件详情 |
| GET | `/plugins/{name}/releases` | 版本列表 |
| GET | `/plugins/{name}/releases/{version}` | 单版本 |
| GET | `/plugins/{name}/security` | 安全报告 |
| POST | `/publish` | 发布 |
| POST | `/scan` | 在线扫描 |
| GET | `/search` | 搜索 |
| GET | `/stats` | 统计 |
| GET | `/namespaces` | 命名空间 |
