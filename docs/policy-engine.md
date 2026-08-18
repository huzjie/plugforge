# 策略引擎

`PolicyEngine` 在安装前做三类判断：

1. **许可证合规**：permissive 放行，copyleft 可配置，proprietary 拒绝
2. **严重度阈值**：`fail_on` 之上阻断
3. **网络控制**：`deny_network=true` 时拒绝一切网络能力插件

违反时抛 `PolicyError`，安装中止。
