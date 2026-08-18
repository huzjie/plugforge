# 15 条静态规则

| ID | 严重度 | 说明 |
| --- | --- | --- |
| PF-R001 | critical | 硬编码 API 密钥 / 令牌 |
| PF-R002 | critical | 数据外传到未知主机 |
| PF-R003 | critical | 无限制动态代码执行 |
| PF-R004 | high | 读取敏感文件（ssh/云凭据） |
| PF-R005 | high | 关闭 TLS 校验 |
| PF-R006 | high | shell 命令注入 |
| PF-R007 | high | 不安全反序列化 |
| PF-R008 | high | base64 混淆载荷 |
| PF-R009 | medium | 绝对路径写入沙箱外 |
| PF-R010 | medium | 递归删除 |
| PF-R011 | medium | 无限网络重试 |
| PF-R012 | medium | 后台进程 |
| PF-R013 | low | 全量收集环境变量 |
| PF-R014 | low | 弱哈希（md5/sha1） |
| PF-R015 | low | 随机数滥用 |

规则定义见 `plugforge/security/rules.py`，可在配置中扩展。
