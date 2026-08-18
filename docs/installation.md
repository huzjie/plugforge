# 安装

## 从源码

```bash
git clone https://github.com/huzjie/plugforge.git
cd plugforge
pip install -e .            # 核心（零依赖）
pip install -e ".[full]"    # 完整（FastAPI/uvicorn/pyyaml/cryptography）
pip install -e ".[dev]"     # 开发（pytest/httpx）
```

## 从 PyPI（规划中）

```bash
pip install plugforge
```

## 依赖说明

| 安装方式 | 依赖 |
| --- | --- |
| 核心 | 无（纯标准库） |
| `[full]` | fastapi, uvicorn, pyyaml, cryptography |
| `[dev]` | pytest, httpx |
