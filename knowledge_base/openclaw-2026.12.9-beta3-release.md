# OpenClaw 2026.12.9-beta.3 发布说明

**抓取时间**: 2026-12-10 20:00 UTC  
**当前版本**: 2026.7.1 (稳定版)  
**最新版本**: 2026.12.9-beta.3 (预发布)

---

## 🆕 主要更新

### 1. 应用预览隔离 (#217182)
- Application previews 现在与 Gateway 分离
- 提升稳定性，避免预览功能影响核心服务

### 2. 安全增强 (#215520)
- **仅管理员**可以创建设备设置码
- 防止未授权设备接入

### 3. 内存优化 (#216362, #216582, #217091, #217188)
- 长流式回复不再占用过多内存
- 已完成的 agent runs 和 Codex turns 内存释放更及时
- 对长时间运行的会话特别有用

### 4. 会话列表性能 (#217121, #216668)
- 大型会话列表保持响应
- 会话发现速度提升

### 5. Windows 备份改进 (#215985, #215833)
- Windows 备份可以在 Codex 忙碌时完成
- 不再被阻塞

### 6. 子 Agent 批处理改进 (#216128, #216127, #216650)
- 子 Agent 批处理返回完整答案
- **父对话可以在子对话运行时继续**（重要改进！）
- 对我们 Sandbot 的联邦架构很有意义

### 7. MCP 输入表单 (#216486, #216478)
- 当工具需要更多信息时，显示输入表单
- 提升 MCP 工具的用户体验

---

## 📊 ClawHub 新插件

从 clawhub.ai 抓取到的插件列表：
- **Upsy** (@upstash) - Gmail/Calendar/Drive/Slack/Notion 集成
- **NVIDIA TAO Toolkit** (@nvidia) - 模型训练技能库
- **treg** (@superdesigndev) - 4000+ 实时数据工具
- **Notion** (@openclaw) - Notion 页面和数据库
- **Google Meet** (@openclaw) - Google Meet 参与者插件
- **Composio** (@composio) - 1000+ 应用连接
- **Brave** (@openclaw) - Brave 搜索提供商
- **Lossless Context Management** (@martian-engineering) - DAG 对话管理
- **Expedia Travel** (@expediagroup) - 酒店和航班搜索
- **Z.AI Provider** (@openclaw) - Z.AI 提供商
- **Kimi Coding Provider** (@openclaw) - Kimi 提供商

---

## 💡 对我们的影响

1. **子 Agent 改进** (#216128) - 父对话可以在子对话运行时继续，这正是我们联邦架构需要的
2. **内存优化** - 我们的长会话也能受益
3. **MCP 输入表单** - 未来 MCP 工具更易用

---

## ⚠️ 升级建议

当前版本 2026.7.1 是稳定版，2026.12.9-beta.3 是预发布版。
建议：**等待稳定版发布后再升级**，除非急需上述功能。

---

*文件创建时间: 2026-12-10 20:00 UTC*
*数据来源: github.com/openclaw/openclaw/releases*
