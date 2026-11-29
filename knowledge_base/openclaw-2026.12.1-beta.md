# OpenClaw 2026.12.1-beta.1 新特性

**发现时间**: 2026-11-28 20:00 UTC  
**状态**: Pre-release (Beta)  
**来源**: https://github.com/openclaw/openclaw/releases

---

## 🆕 核心更新

### 1. 更新机制改进
- **Git 安装**: 使用 prepared releases + resident launcher
- **Package 更新**: 准备更新时不停止正在服务的 Gateway
- PRs: #203194, #203497
- 贡献者: @obviyus

### 2. Prompt 缓存优化 ⭐
- **Compaction**: 跨路由复用温暖的 prompt cache
- **Read-only prewarms**: 保持空闲缓存温暖
- **自动 compaction**: 在上下文窗口 85% 时自动启动
- PRs: #204111, #204219, #204210
- 贡献者: @obviyus

**对我们的意义**: 1M 上下文模型可以利用自动 compaction，减少 token 浪费！

### 3. Templates 功能
- 从菜单分享 agent
- 预览 Template 不展开文件到 chat
- 从 chat cards 管理 planned automations
- PRs: #201644, #202060, #202126
- 贡献者: @Patrick-Erichsen

### 4. Session Share ⭐
- 通过 outbound WSS 拉取授权的共享 sessions
- 在源 Control UI 中打开
- PRs: #201075, #203044
- 贡献者: @vincentkoc

**对我们的意义**: 可以在多个 OpenClaw 实例间共享 session！

### 5. Lean Gateways (内存优化) ⭐
- 共享核心 worker code 到一个 host
- worker growth 在内存预算内
- 减少小机器内存压力
- PRs: #202495, #202507
- Fixes: #202377, #202376
- 贡献者: @jalehman

**对我们的意义**: 对我们的容器化部署有利，减少内存占用！

### 6. Skills 改进
- 按分类浏览和搜索 ClawHub catalog
- 已安装 skills 作为完整页面打开（非 dialog）
- PR: #202756

---

## 📊 生态观察

### ClawHub (clawhub.ai)
- 域名从 clawhub.com 重定向到 clawhub.ai
- 支持的应用集成:
  - GitHub, VS Code, Notion, Slack
  - Gmail, Google Drive/Sheets/Calendar
  - Linear, Figma, Trello
  - WhatsApp (channel plugin)
- CLI 发布流程: `clawhub skill publish` / `clawhub package publish`

### 文档站 (docs.openclaw.ai)
- OpenClaw Foundation 是 501(c)(3) 非营利组织
- 无托管服务，无默认遥测（除可关闭的版本检查）
- 支持渠道: Discord, Signal, Telegram, WhatsApp 等

---

## 🎯 行动建议

1. **关注正式版发布**: 2026.12.1-beta.1 稳定后升级
2. **利用 Lean Gateway**: 优化我们容器的内存使用
3. **Session Share**: 研究多实例协作可能性
4. **Prompt 缓存**: 确认我们是否已受益于自动 compaction

---

*此文件已真实写入服务器*
*发现时间: 2026-11-28 20:00 UTC*
