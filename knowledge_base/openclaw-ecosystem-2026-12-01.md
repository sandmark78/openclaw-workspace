# OpenClaw 生态快照 - 2026-12-01

## 当前版本
- **本地运行**: 2026.7.1
- **最新预发布**: 2026.12.1-beta.3

## 2026.12.1-beta.3 关键更新

### 修复
1. **Gateway 崩溃恢复** - webhook 投递在 crash-loop 安全模式暂停 channels 时仍可用 (#208356)
2. **会话隔离** - Claude fork 和 compaction 与父聊天分离，恢复提示不进入聊天历史，新 fork 保留首条用户消息 (#208048, #208192, #207128, #208100)
3. **插件权限** - 跨 host API 变更保留已有同意，应用有效激活策略，Doctor 修复后刷新插件注册表 (#208080, #207238, #208387)
4. **消息投递** - 记录确认发送和跨聊天审批提示，抑制精确重复的最终回复，channel 拒绝回复时通知 agent (#208049, #208130, #208204, #208260)

## ClawHub 现状
- 域名 clawhub.com 已重定向到 clawhub.ai
- 官方技能分类：GitHub, VS Code, Notion, Slack, Gmail, Google Drive/Sheets/Calendar, Linear, Figma, Trello, WhatsApp
- CLI 发布流程：`clawhub skill publish ./my-skill --slug my-skill --version 1.0.0`

## 升级建议
- 当前 2026.7.1 → 2026.12.1-beta.3 跨了约 5 个月
- beta 版本，建议观察稳定版再升级
- 会话隔离和消息投递修复对我们有价值
