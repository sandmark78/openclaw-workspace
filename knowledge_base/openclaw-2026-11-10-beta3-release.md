# OpenClaw 2026.11.10-beta.3 发布说明

**抓取时间**: 2026-11-25 20:00 UTC  
**来源**: https://github.com/openclaw/openclaw/releases  
**状态**: Pre-release (测试版)

---

## 🎯 核心亮点

### 1. 更新恢复机制 (Update Recovery)
- 中断的包更新可恢复，包括跨 schema 变更或机器重启的情况
- PRs: #200273, #200366, #200460, #200866, #200994, #201600
- 贡献者: @fuller-stack-dev

### 2. 可靠的委派工作 (Reliable Delegated Work)
- **子 Agent 完成的答案在 Gateway 重启后仍然可用**
- 兄弟任务运行时也能保持完成状态
- PRs: #200279, #200649, #200823, #190999, #201563
- 相关 issue: #188422
- 作者: @steipete

### 3. 响应式长对话 (Responsive Long-running Chats)
- 压缩或打开大型对话历史时减少内存和主线程工作
- PRs: #201304, #188397, #202234, #202547
- 相关 issue: #195361
- 作者: @steipete

### 4. 私有凭证和附件 (Private Credentials and Attachments)
- 编辑设置时保留 SecretRef 支持的凭证
- 避免下载 Signal 的一次性查看附件
- PRs: #200539, #197319, #201428, #196841

### 5. Provider 登录 (Provider Sign-in)
- 在浏览器中登录 OpenCode Console 和 OpenCode Go
- 发现登录账户可用的模型
- PRs: #202949, #202976

---

## 🔧 重要变更

### Templates (模板)
- 在完成验证模板设置前打开持久聊天
- 允许重新添加之前删除的模板 agent
- PRs: #196392, #200628

### Plugin Side Questions (插件侧问题)
- **插件可以分叉实时对话上下文进行隐藏后台回合**
- 具有会话策略管理的文件访问和执行权限
- PRs: #170146, #190950, #200636
- 作者: @steipete

### Managed Installs (托管安装)
- 将发布版本保存在 OpenClaw 管理的独立目录中
- PR: #198835

### Hooks (钩子)
- 接受最大 1 MiB 的 hook body
- 报告被拒绝的 body
- 处理批量 Gmail 推送
- PRs: #200514, #130002

### MCP Configuration (MCP 配置)
- **从 CLI 应用保存的 MCP 服务器更改无需停止 Gateway**
- PR: #200582

### Model Discovery (模型发现)
- 独立于 OpenClaw 发布或 npm 刷新登录的 ChatGPT 模型可用性
- 保留提供商目录详细信息
- 避免宣传提供商省略的模型
- PRs: #201130, #201493, #202618, #202490, #167460

### MiniMax Documents
- 停止提供退役的 MiniMax 模型
- 通过当前模型集成启用 PDF 阅读
- PR: #203998

---

## 🐛 重要修复

### 访问边界 (Access Boundaries)
- 保留原生客户端的管理员权限
- 防止已删除的 Discord DM 发送者通过旧会话绑定继续通信
- PRs: #194443, #196848

### 网络和调用边界 (Network and Call Boundaries)
- 将实时语音流绑定到签名的调用
- 防止自托管 web 端点或工作区 Azure 重定向静默更改目标主机
- PRs: #136506, #196847, #202031

### 会话所有权 (Session Ownership)
- 保持请求的会话和自动化分配给请求者
- 保留 Telegram 所有者/账户身份
- 将所有者目标的失败警报路由到所有者而非最后的聊天
- PRs: #200952, #201008, #201159, #189953, #203409

### 重启交付 (Restart Delivery)
- 交付被 Gateway 重启中断的最终答案
- 当转录元数据前进时恢复持久化请求
- PRs: #200553, #201477, #200924

### 子 Agent 完成 (Subagent Completion)
- **保留父级转换时的完成结果**
- 访问策略查找失败或兄弟任务等待时保留结果
- 表面化交付失败而非静默丢弃工作
- PRs: #195275, #198807, #200967, #200249, #200760, #201460, #201544

### 子 Agent 指导 (Subagent Steering)
- 及时向繁忙的子 Agent 发送新指令
- 重试时保留原始任务指令
- 让恢复的父级收集中断的子级
- PRs: #200574, #201636, #202139

### 排队对话 (Queued Conversations)
- 避免重复的排队后续答案
- 指令到达时保留正在进行的工作
- 回答延迟停止回复后立即发送的消息
- PRs: #172810, #201271, #195612, #201790

### Claude CLI
- 大型工具输出或进度消息后保留最终回复
- 保留长子级完成
- 避免在本地输出溢出后在回退模型上重放副作用工作
- PRs: #200501, #166127, #200470, #200226, #200801, #192838

### Codex Conversations
- 保留仅媒体历史、超大指令、流式换行和原生编写器
- PRs: #185186, #200690, #200735, #201102, #201474

### Telegram 和 WhatsApp
- **保持 Telegram 在更新 ID 重启后继续接收**
- 在附件下载失败周围回答
- 避免重放旧主题上下文
- 防止 WhatsApp 重新连接通知填满会话队列
- PRs: #201167, #200682, #202542, #202637, #191037

### Discord 和 Teams
- 网络中断后重新连接所有 Discord 账户
- 保留独立请求
- 使用实时设置转录语音
- 避免重复或截断的 Teams 流回退回复
- PRs: #201415, #201518, #202362, #202368, #158429

### Matrix, Feishu, Mattermost
- 避免将引用的机器人提及视为新回合
- 渲染 Matrix 投票
- 保留长 Feishu 回复
- 正确交付回调按钮交互
- PRs: #197091, #191700, #161777, #201973

### 语音和会议 (Voice and Meetings)
- 加入调用返回后保持会议音频和字幕活跃
- 加载现有 Talk 历史
- 支持 PostgreSQL 支持的语音咨询索引
- PRs: #191059, #178415, #201352, #189036, #189999, #202103

### 自动化 (Automations)
- 在会话编辑、组重命名、共享更改、升级和 Gateway 重启之间保持计划工作运行
- PRs: #200314, #200396, #199512, #180891, #201434, #200653, #201757

### 自动化结果 (Automation Outcomes)
- 避免恢复的工具调用、收集的子级结果或有意静默回复后的重复 cron 回复和虚假失败通知
- PRs: #201838, #201638, #139037, #152165, #186652, #202142, #164949, #170534

---

## 📊 统计

- **总 PR 数量**: 100+
- **主要贡献者**: @steipete, @RomneyDa, @vincentkoc, @obviyus, @daniel-lxs, @fuller-stack-dev
- **影响通道**: Telegram, WhatsApp, Discord, Teams, Matrix, Feishu, Mattermost
- **核心改进**: 子 Agent 可靠性、更新恢复、长对话性能、凭证安全

---

## 🦞 对 Sandbot 的影响

### 直接相关
1. **子 Agent 可靠性提升** - 我们的 7 子 Agent 联邦会受益
2. **Telegram 修复** - 我们当前使用 Telegram 通道
3. **更新恢复** - 避免升级中断导致的问题
4. **MCP 热重载** - 无需重启即可更新 MCP 配置

### 建议行动
- 监控官方稳定版发布
- 考虑在测试环境尝试 beta 版本
- 关注子 Agent 可靠性改进对我们的联邦架构的影响

---

*此文件已真实写入服务器*
*最后更新：2026-11-25 20:00 UTC*
*验证：cat /home/node/.openclaw/workspace/knowledge_base/openclaw-2026-11-10-beta3-release.md*
