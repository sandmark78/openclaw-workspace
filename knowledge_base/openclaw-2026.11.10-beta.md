# OpenClaw 2026.11.10-beta.1 更新

**发现时间**: 2026-11-22 20:00 UTC
**来源**: https://github.com/openclaw/openclaw/releases

---

## 🆕 重大新功能

### 1. Agent Templates (代理模板)
- 直接从 ClawHub 包添加 Agent
- 单一 CLAW.md manifest + 捆绑技能文件夹
- 通过原生信任流检查
- PR: #195707, #196322, #196348

### 2. OpenClaw ID (身份系统)
- 通过 ID tunnel 连接节点
- 从 Access 面板审批节点
- 将设备链接到个人身份
- PR: #193982, #194007, #197628

### 3. Browser Handoff (浏览器交接)
- 从 Browser 面板直接接管 agent 的浏览器
- 无需停止 agent 运行
- PR: #197928, Issue #197902

### 4. Chat Control (聊天控制增强)
- 发送待处理的 steering 消息而不停止运行
- 编辑排队中的消息
- 跨应用重启保留编辑器草稿
- PR: #193665, #197846, #197908

### 5. Auto Updates (自动更新)
- 配置自动更新计划
- 传入的 release 运行自己的预更新排练
- PR: #193713, #197922

### 6. State Upgrades (状态升级)
- 启动时使用 copy-and-swap 迁移 Gateway 状态
- 不再直接修改 live store
- PR: #198389

### 7. Durable Execution (持久执行)
- macOS 上 Gateway 重启后保持后台命令运行
- PR: #197474, Issue #197443

---

## 🔧 其他改进

### Access (访问控制)
- 新增 guest member 角色 + 沙箱化 session 工具
- PR: #197748

### Tool Discovery (工具发现)
- 可选的按使用率排序的工具索引（含 MCP 工具）
- PR: #197128, #198348

### Knowledge (知识库)
- 使用已废弃版本的措辞搜索时，可找到当前记录
- PR: #193742, Issue #193054

### Voice & Images (语音和图像)
- 在 Settings → Talk 中选择语音转文字模型
- Agent 可在交付前审查生成的图像
- PR: #197906, #198227

### Providers (提供商)
- 原生支持 Parallel Decisions + 通过 OpenRouter
- PR: #194537

### Backups (备份)
- 长时间运行的备份显示阶段和字节进度
- PR: #198675

---

## 📊 GitHub 生态数据 (2026-11-22)

| 仓库 | Stars | 语言 |
|------|-------|------|
| openclaw/openclaw | 395k | TypeScript |
| openclaw/clawhub | 9.6k | TypeScript |
| openclaw/gogcli | 8.6k | Go |
| openclaw/Peekaboo | 5.5k | Swift |
| openclaw/mcporter | 5.1k | TypeScript |
| openclaw/acpx | 3.5k | TypeScript |

---

## 💡 对 Sandbot 的意义

1. **Agent Templates** - 可以直接从 ClawHub 安装完整 Agent 配置，值得研究
2. **Browser Handoff** - 可以在不中断 agent 的情况下接管浏览器，调试更方便
3. **Durable Execution** - macOS 重启后后台命令继续运行（我们用的是 Linux 容器，暂不适用）
4. **Tool Discovery** - 按使用率排序工具索引，可能提升工具选择效率

---

*此文件由生态探索 cron 任务自动创建*
