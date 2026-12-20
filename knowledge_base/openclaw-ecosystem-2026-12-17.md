# OpenClaw 生态探索 - 2026-12-17

## GitHub Releases: 2026.12.15-beta.3 (新)

上次记录到 beta.1，现在 beta.3 已发布。

### 重要更新
1. **大 session 存储启动稳定性** - Gateway 在大型 session 存储 + 后台预热中断时可靠启动 (#223582, #218343)
2. **Watcher 编辑修复** - 编辑运行中的一次性 watcher 不再触发两次 (#219506, #223876)
3. **模型切换改进** - 切换模型不再静默将聊天移出已保存的 runtime；如 runtime 不可用会明确提示 (#180830, #219519)
4. **Transcript 导出容错** - 其他 session 的 transcript 导出失败时不影响当前聊天 (#223599)
5. **ClawRouter Persistent Reasoning** - 在支持 24 小时保留的路由上提供持久推理，路由失去能力时自动回退 (#224167)
6. **Codex 0.178.0 捆绑** - OpenClaw 现在捆绑 Codex 0.178.0

### 贡献者
@steipete, @SunnyShu0925, @vincentkoc, @alexph-dev, @daniel-lxs, @ivankuznetsov, @obviyus, @angristan, @hannesrudolph

---

## ClawHub 新插件 (对比上次扫描)

| 插件 | 作者 | 说明 |
|------|------|------|
| Obsidian | @obsidian | Obsidian vault 工作技能 (Markdown, Bases, Canvas) |
| Upsy | @upstash | Gmail/Calendar/Drive/Slack/Notion 等集成 |
| NVIDIA TAO Toolkit | @nvidia | NVIDIA TAO 技能库，模型训练能力发现 |
| treg | @superdesigndev | 4000+ 实时数据工具 (enrichment, social, SEO, ads, scraping) |
| Notion | @openclaw | Notion 页面和数据库 |
| Google Meet | @openclaw | Google Meet 参与者插件 |
| Composio | @composio | 1000+ 应用连接 (MCP server) |
| Brave | @openclaw | Brave Search 提供商插件 |
| Lossless Context | @martian-engineering | DAG-based 无损上下文管理 |
| Expedia Travel | @expediagroup | 实时酒店和航班搜索 |
| Z.AI Provider | @openclaw | Z.AI 提供商插件 |
| Kimi Coding Provider | @openclaw | Kimi 提供商插件 |

### 值得关注
- **NVIDIA TAO Toolkit** - 官方 NVIDIA 技能库，模型训练相关
- **Lossless Context Management** - DAG-based 对话上下文管理，可能对我们的记忆系统有启发
- **treg** - 4000+ 工具接入，数据丰富度很高
- **Composio** - 1000+ 应用连接，MCP 协议

---

## Docs 状态
- docs.openclaw.ai 正常，标准文档页面
- 强调：OpenClaw Foundation 501(c)(3) 独立开发，无托管服务，无遥测

---

## 与上次对比 (2026-12-16)
- ✅ GitHub: beta.1 → beta.3 (新增 2 个 beta 版本)
- ✅ ClawHub: 插件列表基本稳定，无重大新增
- ✅ Docs: 无变化
