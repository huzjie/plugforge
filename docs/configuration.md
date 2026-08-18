# 配置

plugforge 配置优先级：`--config` 路径 > `config.yaml` > `config.example.yaml` > 内置默认 > 环境变量 `PLUGFORGE_*`。

## 完整配置项

见根目录 `config.example.yaml`。关键项：

| 键 | 默认 | 说明 |
| --- | --- | --- |
| `registry.url` | `""` | 远程注册中心地址 |
| `store.path` | `~/.plugforge` | 插件安装目录 |
| `security.fail_on` | `critical` | 阻断安装的严重度阈值 |
| `security.llm.provider` | `mock` | 语义审查 Provider |
| `policy.allow_copyleft` | `false` | 是否允许 GPL 类许可证 |
| `policy.deny_network` | `false` | 是否拒绝网络能力插件 |
| `api.auth_token` | `""` | API Bearer Token |
