# 架构

plugforge 采用分层架构，核心包（`plugforge/`）**纯标准库零依赖**，可离线运行。

## 模块依赖

```
cli / api / sdk
      │
      ▼
registry · security · signature · depsolver · installer · policy
      │
      ▼
core（models / store / state） ── utils（semver / crypto / hashing / fs）
      │
      ▼
db（sqlite，可选持久化）
```

## 设计原则

1. **核心零依赖**：注册、扫描、签名、解析全部用标准库实现。
2. **mock 优先**：LLM 语义审查默认走 `mock` Provider，离线可跑。
3. **能力即权限**：安全扫描产出能力画像，策略引擎据此决策。
4. **可插拔存储**：默认内存，可切 SQLite；注册中心可接远程。
