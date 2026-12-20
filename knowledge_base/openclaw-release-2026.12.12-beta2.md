# OpenClaw 2026.12.12-beta.2 发布记录

**抓取时间**: 2026-12-13 20:00 UTC
**版本**: 2026.12.12-beta.2 (Pre-release)
**来源**: https://github.com/openclaw/openclaw/releases

---

## 🆕 重大更新

### 1. GPT-6.3 Astra 支持
- 通过内置 Codex 运行时使用 GPT-6.3 Astra
- 支持 Persistent reasoning（持久推理）模式
- 音频转录也可选用 GPT-6.3 Astra
- PR: #218671, #218618, #218616, #218626, #218629

### 2. 聊天恢复机制改进
- Gateway 优雅重启时，部分确认的回复保持 pending 状态
- 子 agent 结果到达时不阻塞聊天
- PR: #216540, #218084, #209840, #218720, #217796

### 3. OpenClaw ID 远程会话
- 显示实时浏览器和桌面视图
- 支持 Mermaid 图表渲染
- PR: #218061, #218239, #218025

### 4. Linux NVIDIA GPU 修复
- 桌面版在 NVIDIA GPU 的 Linux 系统上启动更可靠
- PR: #216837

---

## 🔧 其他变更

### Plugin SDK
- 托管模型提供商可查询上游模型元数据
- Microsoft Foundry 和 Vercel AI Gateway 已使用

### 发布流程
- 验证过的 beta 版本可自动在 Discord 频道发布通知

---

## 🔒 安全修复（重要）

### 群组权限
- 请求者的工具和媒体权限一致应用
- 包括出站附件、语音笔记、授权记忆召回

### Agent 权限
- MCP 客户端限制在已授权工具范围内
- skill allowlist 对 Claude 和 Cursor 生效
- 设备/聊天权限在恢复 Codex 或选择原生模型时生效

### 沙箱权限
- 新的 Podman 沙箱需明确同意才能访问宿主机
- OpenShell 创建策略由操作员控制

### 登录和配对
- 移除配对设备时撤销引导凭证
- 需要明确的所有者配对
- Gmail webhook 设置 token 脱敏
- onboarding 时验证引用的 API 密钥

---

## 📌 对我们的影响

1. **GPT-6.3 Astra** - 如果百炼支持，可考虑升级模型
2. **聊天恢复改进** - 对我们的心跳/重启稳定性有帮助
3. **安全修复** - 权限控制更严格，值得升级
4. **Mermaid 渲染** - WebUI 可以直接看图表了

---

*此文件由生态探索 cron 自动创建*
