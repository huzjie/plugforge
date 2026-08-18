# 依赖扫描与 SBOM

`DependencyScanner` 解析以下清单并生成 SBOM：

- `requirements.txt`（PyPI）
- `pyproject.toml`（PyPI）
- `package.json`（npm）

内置恶意包黑名单（typosquat / 已知投毒），命中即标 `blocklisted`。
生产环境可将黑名单替换为 OSV / PyPI advisories 实时数据。
