# OpenClaw 2026.12.1-beta.4 更新日志

**抓取时间**: 2026-12-04 20:00 UTC
**当前版本**: 2026.7.1
**最新版本**: 2026.12.1-beta.4 (Pre-release)
**差距**: 约 5 个月的版本差距

---

## 重点更新

### 1. Gateway 重启与重连优化
- 优雅重启时消息保持队列不丢失
- 重试通知会警告之前的工作可能已执行
- 频道轮次可在计划账户重连后继续
- PR: #204848, #208406, #208736

### 2. 聊天历史可读性改进
- 超大消息不再导致整个会话/隐身工件不可读
- 长对话的 fork 保持可搜索历史
- PR: #203444, #209095, #205671

### 3. 服务安装更新更安全
- Root 更新保留服务账户状态
- 插件更新失败时核心更新仍可完成并可重试
- PR: #209068, #209205

### 4. 一次性自动化更可靠
- 重试在暂停、恢复和中断手动运行后存活
- 等待 provider 速率限制重置
- CLI 中可见重试时间
- PR: #209426, #209215, #209234, #209107

---

## ClawHub 热门技能 (2026-12-04 快照)

| 技能 | 作者 | 安装量 | 说明 |
|------|------|--------|------|
| self-improving agent | @pskoett | 4k/497k | 自我改进代理 |
| Skill Vetter | @spclaudehome | 1.3k/286k | 安全优先技能审查 |
| Self-Improving + Proactive | @ivangdavila | 1.3k/217k | 自反思+自学习+自组织记忆 |
| Gog (Google Workspace) | @steipete | 964/201k | Gmail/Calendar/Drive CLI |
| Proactive Agent | @halthelobster | 835/181k | 主动型 Agent |
| Multi Search Engine | @gpyangyoujun | 772/167k | 16 搜索引擎 (7中+9国际) |
| Humanizer | @biostartechnology | 726/137k | 去除 AI 写作痕迹 |
| Free Ride | @shaivpidadi | 496/73.6k | OpenRouter 免费模型 |
| API Gateway | @byungkyu | 395/89.5k | 第三方 API 网关 (13h前更新) |

---

## 升级建议

⚠️ 当前版本 2026.7.1 与最新 beta 差距较大
- beta 版本可能有稳定性风险
- 建议等 stable release 再升级
- 如需升级，先备份 workspace 和配置

---

## docs.openclaw.ai 状态
- 文档正常访问
- Node.js 要求: 24.16.0+ (24.x) 或 26.1.0+ (推荐 Node 26)
- 安全修复: 24.22.1+/26.12.1+
- 安装方式: curl 脚本 / npx / Docker / Nix
