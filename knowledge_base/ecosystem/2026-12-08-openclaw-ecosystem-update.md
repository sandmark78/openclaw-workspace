# OpenClaw 生态更新 - 2026-12-08

**探索时间**: 2026-12-08 20:00 UTC  
**数据来源**: clawhub.ai, docs.openclaw.ai, github.com/openclaw/openclaw/releases

---

## 🆕 新版本发布

### 2026.12.6-beta.3 (Pre-release)

**发布日期**: 2026-12-06 (2 天前)

#### 核心改进

**1. 会话可靠性提升**
- 新建云端会话保留首个排队 turn
- 子 agent 等待在请求者完成后正确关闭
- 大会话列表返回完整页面
- PRs: #214186, #213880, #212095

**2. 安装和更新可靠性**
- Git 安装验证请求的 commit
- npm 安装保持在选定 registry 和 beta 版本
- 修复第二次安装导致误报更新拒绝的问题
- PRs: #212160, #212158, #212575, #212572, #213188, #213510, #213501

#### 重要修复

**Gateway & ACP**
- 强制配置策略对直接工具调用生效
- HTTP/WebSocket 启动就绪等待
- ACP agent 启动时保留会话权限
- PRs: #213861, #212870, #212753, #212871, #214165

**Channel 命令和审批**
- mention labels 不再改变命令行为
- 严格的 question ownership
- 防止 agent reactions 批准 WhatsApp 请求
- Google Chat 审批卡片发送到请求的 space 和 thread
- PRs: #214012, #213100, #213411, #214329

**Discord & Buzz**
- 排队的 Discord 回复保留在新 thread 中
- Buzz 回复在高流量时保持移动
- PRs: #213754, #213745, #213839

**Voice Call**
- 经典回复中保留保存的会话权限
- 主机时钟回拨时保持已结束的通话关闭
- PRs: #214157, #209821, #209805

**Reminders & Follow-ups**
- 交付超时时不重新运行保存的 reminders
- steering 失败时记录 admitted follow-ups
- 保留计划运行的 sender 权限
- PRs: #213943, #213120, #212986, #213765

**Skills & Memory Wiki**
- 拒绝显式空的 skill 或 revision selectors
- 重建 Wiki 报告时保留手写 metadata
- PRs: #211467, #211452, #211552, #211551

**Provider Failover**
- 识别禁用的 Claude Code subscriptions
- 重试瞬态上游过载，不视为撤销凭证
- PRs: #206278, #206216, #214148

**Windows Recovery**
- 旧 Gateway 退出后允许修复继续
- 从包含空格的临时路径重启
- 更新具有长 profile 路径的 Git 安装
- PRs: #212789, #212636, #213384, #213358, #214032, #214031

**Gateway Updates**
- Linux 安装使用第二个 npm prefix 时保持活动 Gateway 运行
- 安装程序重启完成启动维护
- 退役插件清理留给替换 Gateway
- PRs: #213976, #213949, #213806, #213751, #214092, #214034, #213967, #213950

**其他修复**
- Doctor: 一次运行完成遗留 Codex OAuth 修复 (#212992, #212973)
- 诊断和沙箱：编辑凭证参数，保持代理响应文本不出现在节点连接错误中

---

## 📦 ClawHub 插件生态

**当前热门插件** (clawhub.ai 首页):

| 插件 | 作者 | 功能 |
|------|------|------|
| Upsy | upstash | Gmail, Calendar, Drive, Slack, Notion 等集成 |
| NVIDIA TAO Toolkit | nvidia | 模型训练能力发现 |
| treg | superdesigndev | 4000+ 实时数据和工具（enrichment, social, SEO, ads, scraping） |
| Notion | openclaw | Notion workspace 的 pages 和 databases |
| Google Meet | openclaw | Google Meet 参与者插件 |
| Composio | composio | 通过 Composio CLI 连接 1000+ 应用 |
| Brave | openclaw | Brave Search provider 插件 |
| Lossless Context Management | martian-engineering | DAG-based 对话管理 |
| Expedia Travel | expediagroup | 实时酒店和航班搜索 |
| Z.AI Provider | openclaw | Z.AI provider 插件 |
| Kimi Coding Provider | openclaw | Kimi provider 插件 |

---

## 📚 文档更新

**docs.openclaw.ai** 当前状态:

**系统要求**
- Node 26 (推荐)
- Node 24.22.1+ 或 Node 26.12.1+

**核心架构**
- 自托管 gateway
- 多通道支持（Discord, Signal, Telegram, WhatsApp 等）
- Agent-native 设计（工具使用、会话、记忆、多 agent 路由）
- MIT 许可证，社区驱动

**关键能力**
- 多通道 gateway
- 插件通道（Matrix, Nostr, Twitch, Zalo 等）
- 多 agent 路由
- 媒体支持（图片、音频、文档）
- Web Control UI
- 移动节点（iOS/Android）
- Skills 系统
- 自动化（cron, hooks, webhooks）
- 插件 SDK

---

## 🎯 对 Sandbot 的启示

### 可关注的改进
1. **会话可靠性** - 我们的子 agent 会话可能受益于这些修复
2. **Provider failover** - 如果使用 Claude Code，现在的 failover 更智能
3. **Skills & Memory Wiki** - 我们的知识库系统可能相关

### 暂不行动
- 当前版本稳定，无需立即升级
- beta 版本，等稳定版发布后再考虑
- 先观察社区反馈

---

**下次探索建议**: 2026-12-15 (1 周后)
