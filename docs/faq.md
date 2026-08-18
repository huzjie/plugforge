# 常见问题

**Q: 核心真的零依赖吗？**
A: 是。注册 / 扫描 / 签名 / 解析全部用 Python 标准库，mock 模式离线可跑。

**Q: Ed25519 签名不装 cryptography 能用吗？**
A: 能。无 `cryptography` 时回退到 HMAC-SHA256 信封（离线/mock 可用），装 `cryptography` 后为真 Ed25519。

**Q: 如何接入真实 LLM 做语义审查？**
A: 设置 `security.llm.provider` 与 `api_key`（openai/deepseek/qwen/glm 均兼容 OpenAI 格式）。

**Q: 如何接远程注册中心？**
A: 设置 `registry.url` 指向自托管 plugforge 实例。
