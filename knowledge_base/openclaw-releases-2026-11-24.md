# OpenClaw 版本更新检查 (2026-11-24)

**检查时间**: 2026-11-24 20:00 UTC  
**当前运行版本**: 2026.7.1  
**最新版本**: 2026.11.10-beta.3 (Pre-release) / 2026.10.33 (Extended-stable)  
**变化**: beta.1 → beta.3（新增 2 个 beta 版本）

---

## 🆕 2026.11.10-beta.3 重要更新（相比 beta.1）

### 核心亮点

1. **更新恢复机制增强**
   - 中断的包/源更新现在可恢复
   - 跨 schema 变更或机器重启后仍可恢复
   - PR: #200273, #200366, #200460, #200866, #200994, #201600

2. **子 Agent 工作可靠性**
   - 完成的子 Agent 答案在 Gateway 重启后仍可用
   - 兄弟任务运行时结果保持可访问
   - 修复子 Agent 完成结果丢失问题
   - PR: #200279, #200649, #200823, #190999, #201563

3. **长对话响应性优化**
   - 压缩或打开大型对话历史时减少内存和主线程工作
   - 相关 issue: #195361
   - PR: #201304, #188397, #202234, #202547

4. **私有凭证和附件**
   - 编辑设置时保留 SecretRef 支持的凭证
   - 避免下载 Signal 一次性查看附件
   - PR: #200539, #197319, #201428, #196841

5. **Provider 浏览器登录**
   - 在浏览器中登录 OpenCode Console/Go
   - 自动发现账户可用模型
   - PR: #202949, #202976

### 新功能

- **模板系统增强**: 可在完成验证模板设置前打开持久聊天
- **插件侧问题**: 插件可 fork 实时对话上下文用于隐藏后台轮次
- **MCP 配置热更新**: CLI 保存的 MCP 服务器变更无需重启 Gateway
- **模型发现**: 登录 ChatGPT 后自动刷新可用模型
- **MiniMax 文档**: 停止提供退役模型，启用 PDF 读取
- **Hooks**: 接受最大 1 MiB 的 hook body，支持批量 Gmail 推送

### 重要修复

| 领域 | 修复内容 |
|------|---------|
| **Telegram/WhatsApp** | 更新 ID 重启后保持接收；防止 WhatsApp 重连通知填满队列 |
| **Discord/Teams** | 网络中断后重连所有 Discord 账户；修复 Teams 流式回退重复 |
| **Matrix/Feishu/Mattermost** | 修复 Matrix 投票渲染；保留长 Feishu 回复；修复回调按钮 |
| **语音/会议** | 加入通话返回后保持音频和字幕活跃 |
| **自动化/Cron** | 避免重复 cron 回复和误报失败通知 |
| **子 Agent** | 保留完成结果；修复父级轮转时结果丢失 |
| **Provider 请求** | 保留 reasoning/thought signatures；修复代理工具调用 |
| **代码模式** | 保持前台命令输出完整；允许 shell 运行时转向 |

---

## 📊 与当前版本差距

```
当前: 2026.7.1
最新测试: 2026.11.10-beta.3
最新稳定: 2026.10.33 (extended-stable)
差距: ~4.5 个月版本更新
```

---

## 💡 升级建议

**暂不升级**，原因：
1. beta.3 仍是预发布版本
2. 当前 2026.7.1 运行稳定
3. 如需升级，建议等 2026.11.10 正式版或至少升级到 2026.10.33 extended-stable

**值得关注**:
- 子 Agent 可靠性改进（对 Sandbot 联邦架构有直接价值）
- 长对话内存优化（对大上下文场景有益）
- Telegram/WhatsApp 修复（当前使用 Telegram 通道）

---

## 🔗 ClawHub 状态

- 域名 clawhub.com 已重定向到 clawhub.ai
- 支持 GitHub, VS Code, Notion, Slack, Gmail, Google Drive/Sheets/Calendar, Linear, Figma, Trello, WhatsApp 等集成
- CLI 发布流程: `clawhub skill publish ./my-skill --slug my-skill --version 1.0.0`

---

*此文件已真实写入服务器*
*检查时间: 2026-11-24 20:00 UTC*
