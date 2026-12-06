# OpenClaw 2026.12.3 版本更新

**发现时间**: 2026-12-06 20:00 UTC  
**当前版本**: 2026.7.1  
**最新版本**: 2026.12.3  
**状态**: ⚠️ 落后多个版本，建议升级

---

## 重要更新摘要 (2026.12.3)

### 安全相关
- **插件安装安全**: 中断安装的插件在能力被批准前无法加载 (#211376)
- **连接权限**: 撤销的 MCP relay 授权停止授权工作 (#211330)
- **工具审批**: allow-once 授权仅覆盖一次 Codex MCP 调用 (#211269)

### 新功能
- **Gemini 4 in Talk**: 支持 Gemini 4 Live 对话和摄像头视觉响应 (#211333)
- **ACP 历史恢复**: 重新打开会话恢复早期消息，包括大型聊天 (#210641)
- **长聊天恢复**: 小上下文聊天在输出空间不足时恢复 (#210841)

### 模型相关
- **模型回退改进**: 模型卡住时可自动切换到备用模型 (#209416)
- **速率限制后避免重复命令**: 限流后不重新运行命令 (#210904)

### 通道改进
- **WhatsApp/Matrix**: 允许列表无可用条目时拒绝消息 (#207441)
- **Slack/Feishu 线程连续性**: 后续消息可到达运行中的 turn (#211261)
- **Windows 升级恢复**: Doctor 可从旧 npm 安装恢复 Gateway (#210283)

### 自动化
- **脚本自动化区分**: 后台命令与暂停的 agent 工作区分 (#210836)
- **部分重置需 opt-in**: 如果新数据库阻止完全重置，默认取消 (#210992)

---

## 升级建议

```bash
# 升级命令
openclaw update

# 或重新安装
curl -fsSL https://openclaw.ai/install.sh | bash
```

**注意**: 升级前备份配置和数据

---

## ClawHub 新插件 (2026-12-06 抓取)

| 插件 | 作者 | 描述 |
|------|------|------|
| Upsy | @upstash | Gmail/Calendar/Drive/Slack/Notion 集成 |
| NVIDIA TAO Toolkit | @nvidia | 模型训练技能库 |
| treg | @superdesigndev | 4000+ 实时数据工具 |
| Notion | @openclaw | Notion 页面和数据库 |
| Google Meet | @openclaw | Google Meet 参与者插件 |
| Composio | @composio | 连接 1000+ 应用 |
| Brave | @openclaw | Brave Search 提供商 |
| Lossless Context | @martian-engineering | DAG 对话管理 |
| Expedia Travel | @expediagroup | 酒店和航班搜索 |
| Z.AI Provider | @openclaw | Z.AI 提供商 |
| Kimi Coding Provider | @openclaw | Kimi 提供商 |

---

*数据来源: https://github.com/openclaw/openclaw/releases*
*抓取时间: 2026-12-06 20:00 UTC*
