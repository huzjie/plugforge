# CVSS 3.1 评分

plugforge 内置 CVSS 3.1 基分计算器（`plugforge/security/cvss.py`），
可将严重度映射为 CVSS 向量与分数：

| 严重度 | 代表 CVSS | 分数 |
| --- | --- | --- |
| critical | AV:N/AC:L/PR:N/UI:N/S:C/C:H/I:H/A:H | 10.0 |
| high | AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N | 9.1 |
| medium | AV:N/AC:L/PR:L/UI:N/S:U/C:L/I:L/A:N | 6.3 |
| low | AV:L/AC:H/PR:L/UI:R/S:U/C:L/I:N/A:N | 2.0 |
