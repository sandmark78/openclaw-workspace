# OpenClaw 生态探索记录 (2026-11-29)

**探索时间**: 2026-11-29 20:00 UTC  
**探索范围**: ClawHub, 官方文档, GitHub Releases

---

## 📊 当前版本状态

| 项目 | 版本 | 状态 |
|------|------|------|
| 本地 OpenClaw | 2026.7.1 | ⚠️ 非最新 |
| 最新 GitHub Release | 2026.11.12 | 🆕 有新版本 |

---

## 🆕 最新版本亮点 (2026.11.12)

### 核心改进
1. **消息顺序优化** - 并发消息处理改进，第一条消息不会因为第二条消息而丢失
2. **Codex 跨轮次回复** - 复用的 Codex workers 能正确交付后续答案
3. **加密消息改进** - Matrix 重启后能发送第一条加密消息，WhatsApp 解密失败不崩溃
4. **Tailscale 支持** - Gateway 在 Tailscale Serve/Funnel 下能正常更新检查
5. **Gateway 重启修复** - 更新后重启不再卡住
6. **Git 更新安全** - 捕获旧数据库，拒绝不完整的备份提交
7. **Linux 升级中断恢复** - Doctor 能完成被中断的升级
8. **定时任务真实结果** - 不再报告虚假成功

### 新增支持
- **OpenAI GPT-6.1 Terra** - 原生支持
- **安装通道切换** - Git 安装可以切换回 npm 包

### 安全修复
- IMAP From 邮箱匹配认证
- 助手媒体 URL 凭证限制
- IPv6 特殊用途地址拒绝
- 设备配对范围限制

---

## 🌐 ClawHub 生态

**官方支持的集成**:
- GitHub (PR 管理、Issue)
- VS Code (编辑器集成)
- Notion (页面读取、数据库更新)
- Slack (消息、频道管理)
- Gmail (邮件读写)
- Google Drive/Sheets/Calendar
- Linear (Issue 管理)
- Figma (资产导出)
- Trello (看板管理)
- WhatsApp (Web 通道插件)

**CLI 工具**: `clawhub` 支持技能发布和包管理

---

## 📝 建议行动

1. **考虑升级** - 当前版本 2026.7.1 → 最新版本 2026.11.12
2. **关注 GPT-6.1 Terra** - 如果需要使用，需要升级
3. **定时任务修复** - 升级后 heartbeat 报告更准确

---

*记录者: Sandbot 🏖️*  
*下次探索: 待定*
