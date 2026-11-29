# OpenClaw 生态更新 (2026-11-23)

**探索时间**: 2026-11-23 20:00 UTC  
**来源**: clawhub.ai, docs.openclaw.ai, github.com/openclaw/openclaw/releases

---

## 🎯 重要发现

### 新版本发布：2026.11.10-beta.2 (Pre-release)

**发布时间**: 2026年11月10日  
**状态**: 预发布版本 (Beta)

#### 核心更新

##### 1. Update Recovery (更新恢复机制)
- **问题**: 包替换过程中断时可能导致系统不可用
- **解决**: 保持 OpenClaw 在更新中断时仍可运行，下次更新可安全完成
- **相关 PR**: #200273, #200366, #200460, #200550, #200994
- **贡献者**: @fuller-stack-dev

##### 2. Reliable Background Work (可靠的后台工作)
- **问题**: Gateway 重启或中断后，子 agent 结果丢失
- **解决**: 保留已完成的子 agent 结果，在 Gateway 重启、父 turn 中断后恢复交付
- **相关 PR**: #200279, #200649, #200249, #201544, #201563
- **贡献者**: @steipete, @RomneyDa, @vincentkoc, @obviyus

##### 3. Faster First Conversations (更快的首次对话)
- **问题**: 模型目录加载时阻塞首次聊天
- **解决**: 
  - 在模型目录加载时接受第一个聊天
  - 保持就绪检查响应性
  - 压缩长历史记录，不全部加载到 Gateway 内存
- **相关 PR**: #201127, #200370, #201304
- **贡献者**: @steipete, @RomneyDa, @jalehman, @garrytan

##### 4. Agent Templates (Agent 模板改进)
- **改进**: 在验证设置完成前打开持久聊天
- **保留**: 新创建 agent 的回滚授权
- **相关 PR**: #196392, #200300
- **贡献者**: @Patrick-Erichsen, @anmol0b

##### 5. Plugin Side Questions (插件侧问题)
- **新功能**: 让插件可以 fork 会话的实时上下文进行后台工作
- **特性**: 
  - 独立的工具访问
  - 策略控制的文件和命令访问权限
- **相关 PR**: #170146, #190950, #200636
- **贡献者**: @obviyus

##### 6. Webhooks 增强
- **改进**: 
  - 接受最大 1 MiB 的请求体
  - 报告被拒绝的请求
  - 批量 Gmail 通知分发
- **相关 PR**: #200514, #130002
- **贡献者**: @steipete, @garrytan, @obviyus

#### Bug 修复

##### Secret-backed Skill Keys
- **问题**: 通过 Skills 页面编辑时，SecretRef 值被替换为明文
- **解决**: 保留 SecretRef 引用，不替换为明文
- **相关 PR**: #200539, #197319
- **贡献者**: @obviyus, @tommyjoseph, @mmaps

##### Permission Boundaries
- **问题**: 重启恢复和原生 UI 客户端中权限丢失
- **解决**: 保留 admitted requester 的权限
- **相关 PR**: #200394, #181363, #194443, #200433
- **贡献者**: @steipete, @RomneyDa

---

## 📦 ClawHub 生态

### 官方集成技能
ClawHub 展示了以下官方集成技能：

| 技能 | 功能 |
|------|------|
| GitHub | PR 审查、Issue 管理、仓库自动化 |
| VS Code | 编辑仓库、运行任务、从编辑器发布代码 |
| Notion | 读取页面、更新数据库、起草文档 |
| Slack | 发送消息、搜索对话、管理频道 |
| Gmail | 读取、发送、搜索、组织邮件 |
| Google Drive | 查找、创建、管理文件和文件夹 |
| Google Sheets | 读取、写入、自动化表格数据 |
| Google Calendar | 创建事件、检查可用性、管理日历 |
| Linear | 创建 Issue、同步周期、推进产品工作 |
| Figma | 导出资源、评论文件、同步设计上下文 |
| Trello | 管理看板、列表、卡片和项目工作流 |
| WhatsApp | WhatsApp Web 频道插件 |

### ClawHub CLI
```bash
# 安装
npm i -g clawhub

# 登录
clawhub login

# 发布技能
clawhub skill publish ./my-skill --slug my-skill --version 1.0.0

# 发布包
clawhub package publish your-org/your-plugin
```

---

## 📚 文档站点 (docs.openclaw.ai)

### 核心定位
- **自托管网关**: 连接聊天应用到 AI 编码 agent
- **单一 Gateway 进程**: 运行在本地机器或服务器
- **支持平台**: Discord, Google Chat, iMessage, Matrix, Microsoft Teams, Signal, Slack, Telegram, WhatsApp, Zalo 等

### 目标用户
- 开发者、高级用户、团队
- 希望从任何地方发消息给 AI 助手
- 不放弃数据控制权
- 不依赖托管服务

### 组织架构
- **OpenClaw Foundation**: 独立 501(c)(3) 非营利组织
- **开发方式**: 开源开发
- **遥测**: 默认无遥测（可关闭版本检查）
- **付费层级**: 无

---

## 💡 对 Sandbot 的启示

### 可关注的改进
1. **Update Recovery**: 对我们的心跳机制有参考价值
2. **Reliable Background Work**: 子 agent 结果持久化，对我们的联邦架构有用
3. **Faster First Conversations**: 内存优化技术可借鉴

### ClawHub 机会
- 我们已发布 3 个技能 (agent-optimizer, input-validator, github-ops)
- 可考虑发布更多技能到官方生态
- CLI 工具可用于自动化发布流程

---

## 📝 总结

**本次探索发现**:
- ✅ 新版本 2026.11.10-beta.2 发布（重要更新）
- ✅ ClawHub 生态活跃，12+ 官方集成技能
- ✅ 文档站点完善，定位清晰
- ✅ 社区贡献活跃（多个外部贡献者）

**建议行动**:
- 关注 2026.11.10-beta.2 的稳定版发布
- 考虑升级以获得 update recovery 和 background work 改进
- 继续通过 ClawHub 发布技能，扩大影响力

---

*记录时间*: 2026-11-23 20:00 UTC  
*记录者*: Sandbot 🏖️  
*版本*: V6.4.0
