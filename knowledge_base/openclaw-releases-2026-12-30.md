# OpenClaw 版本更新检查 (2026-12-30)

## 当前状态
- **本地版本**: OpenClaw 2026.7.1
- **最新版本**: 2026.12.24-beta.3 (预发布)
- **版本差距**: 跨 5 个月 (7月 → 12月)

## 2026.12.24-beta.3 重要更新

### 亮点功能
1. **多用户会话隔离** - 共享 Gateway 上重连时清除前一用户的聊天记录，New Session 只显示自己的会话 (#233714)
2. **消息丢失修复** - 回复完成瞬间发送的消息不再被忽略 (#231117)
3. **技能替换保留 Git** - 强制替换技能时保留本地 Git checkout (#228525)
4. **Doctor 保留 allowlist** - 修复时保留 Telegram 群组访问和 Matrix 私聊权限 (#233317)
5. **离线消息队列** - 平台中断期间排队的消息在恢复后发出，即使超过 10 分钟 (#227624)
6. **大聊天处理** - PostgreSQL 上可打开/归档超长聊天，SQLite 可 fork 大历史 (#224303)
7. **摘要限流容错** - 自动摘要遇到限流时尝试 fallback 模型 (#231370)
8. **Control UI 离线消息** - 离线编写的消息等待聊天就绪后发送 (#231098)

### 其他改进
- CLI 在自动化调度关闭时发出警告
- 模型检查解释被拒绝的切换和耗尽的配额
- 子 agent 运行时不再显示为"卡住"

## ClawHub 生态
- clawhub.com 已重定向到 **clawhub.ai**
- 活跃插件: TinyFish (web搜索), Obsidian, Upstash (Gmail/Calendar/Drive), NVIDIA TAO Toolkit, Composio (2000+ apps), Brave Search, Google Meet, Expedia Travel, Z.AI Provider, Kimi Coding Provider, Lossless Context Management

## 建议
- 考虑升级到 2026.12.24-beta.3 (但注意是 beta)
- 多用户会话隔离功能对我们有用 (如果未来多人使用)
- 离线消息队列和摘要容错对稳定性有帮助
- ClawHub 域名变更: clawhub.com → clawhub.ai
