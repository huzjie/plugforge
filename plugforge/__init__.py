# -*- coding: utf-8 -*-
"""
plugforge — AI Agent 插件生态治理与供应链安全平台。

面向 DeepSeek Harness / LangChain 等 Agent 框架的「插件注册中心 + 安全审查 +
供应链溯源 + 依赖解析 + 策略治理」一体化平台。内核零第三方依赖，``mock``
模式完全离线可跑，填入 API Key 即连真实模型做语义审查。

核心能力：
  * registry   插件注册中心（发布 / 版本 / 命名空间 / 搜索 / 索引）
  * security   安全审查（静态规则 / 可疑 API / 依赖审计 / SBOM / CVSS）
  * signature  签名与溯源（Ed25519 签名 + 哈希链 provenance）
  * depsolver  依赖解析（拓扑排序 / 版本冲突 / 循环检测 / 平台兼容）
  * installer  安装器（下载 / 校验 / 热加载 / 锁定 / 回滚）
  * policy     策略引擎（安装策略 / 许可合规 / 网络访问控制）
  * api        FastAPI 控制面（REST）
  * cli        plugforge 命令行（search/install/publish/scan/verify/doctor）
  * sdk        Python + TypeScript SDK
  * web        React 深色控制台
"""
from .version import __version__

__all__ = ["__version__"]
