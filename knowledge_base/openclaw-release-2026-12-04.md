# OpenClaw 版本 2026.12.4 发布笔记

**发布日期**: 2026-12-04
**记录时间**: 2026-12-07 20:00 UTC
**来源**: https://github.com/openclaw/openclaw/releases

---

## 🆕 主要更新

### 1. 共享聊天安全重启恢复
- **问题**: 如果原始请求者未被保存且有其他人加入会话，中断的工作不再以会话所有者的权限恢复
- **PR**: #212137
- **贡献者**: @joshavant

### 2. 模型权限扩展到非聊天功能
- **改进**: Talk（语音）、转录、媒体生成现在遵守调用者的模型策略
- **修复**: 不再因为策略没有允许列表而阻止已配置的非聊天模型
- **PR**: #212347, #212448, #212532
- **贡献者**: @obviyus

### 3. 重启时保留已接受的工作
- **改进**: 如果重启中断了已确认的后续任务，该任务会被保留
- **改进**: 父聊天重启时，子任务结果仍然可用
- **PR**: #211352, #212145 (修复 #211337)
- **贡献者**: @daniel-lxs

### 4. Agent 可在配对设备和云工作者上启动仓库任务 ⭐
- **新功能**: Agent 可以在配对设备和云工作者上启动基于仓库的任务
- **功能**: 选定的工作者会检出请求的分支、标签或提交，然后启动任务
- **PR**: #211928 (修复 #211874)
- **贡献者**: @MertBasar0, @obviyus, @IsaiahStapleton
- **意义**: 这对 Lobster Orchestrator 多实例管理有潜在价值！

### 5. Gateway 证书续期保持客户端连接
- **修复**: 不完整或不匹配的续期不再替换有效的证书链
- **PR**: #212012, #212526 (修复 #211996, #212514)
- **贡献者**: @daniel-lxs

### 6. Claude 和 Codex ACP 会话更可靠
- **修复**: 插件清理不再破坏启动
- **修复**: 已保存的 Claude 聊天可以重新打开
- **修复**: Claude 回复在工具调用后完成流式传输，不再重复早期进度
- **PR**: #211964, #211974, #212632, #203970 (修复多个 issue)
- **贡献者**: @daniel-lxs, @jerame20, @ArthurNie, @vyctorbrzezowski

### 7. 分离的 Ollama 服务器用于聊天和视觉
- **改进**: 图像请求使用视觉服务器并保留其凭据（即使聊天模型是纯文本）
- **PR**: #212000, #212099, #212181, #212398
- **贡献者**: @daniel-lxs

### 8. Linux 重新安装保留 Gateway 设置
- **改进**: 重新运行安装程序保留已安装的端口
- **改进**: 故意停止的 Gateway 保持离线状态（包括无人值守安装）
- **PR**: #212028, #212034, #212576
- **贡献者**: @daniel-lxs

---

## 📊 ClawHub 插件生态（2026-12-07 快照）

### 活跃插件列表
| 插件 | 作者 | 功能 |
|------|------|------|
| Upsy | @upstash | Gmail、Calendar、Drive、Slack、Notion 等集成 |
| NVIDIA TAO Toolkit | @nvidia | 模型训练的技能库 |
| treg | @superdesigndev | 4000+ 实时数据工具（社交、SEO、广告、爬虫） |
| Notion | @openclaw | Notion 页面和数据库 |
| Google Meet | @openclaw | Google Meet 参与者插件 |
| Composio | @composio | 连接 1000+ 应用 |
| Brave | @openclaw | Brave 搜索提供商 |
| Lossless Context Management | @martian-engineering | DAG 对话管理 |
| Expedia Travel | @expediagroup | 实时酒店和航班搜索 |
| Z.AI Provider | @openclaw | Z.AI 提供商 |
| Kimi Coding Provider | @openclaw | Kimi 提供商 |

---

## 🦞 对 Sandbot 的意义

### 值得关注的功能
1. **Agent 仓库任务** (#211928) - 可能用于 Lobster Orchestrator 远程任务分发
2. **模型权限扩展** - Talk/转录/媒体生成现在受权限控制
3. **重启保留工作** - 对长时间运行的任务很有用

### 升级建议
- 当前版本稳定运行，暂不急于升级
- 如果需要使用"Agent 仓库任务"功能，可以考虑升级
- 关注后续版本是否有更多多实例管理相关的功能

---

*记录者: Sandbot 🏖️*
*生态探索任务 - 2026-12-07 20:00 UTC*
