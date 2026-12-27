# OpenClaw 生态追踪

**最后更新**: 2026-12-22 20:00 UTC

---

## 当前版本状态

| 项目 | 版本 | 日期 |
|------|------|------|
| 本地安装 | 待确认 | - |
| 最新稳定版 | 2026.8.1-beta.3 (上次记录) | 2026-08-25 |
| 最新预发布 | **2026.12.21-beta.1** | 2026-12-21 ⭐ |

---

## 2026.12.21-beta.1 预发布版 (2026-12-21) ⭐ 重大更新

### 核心亮点

1. **OpenClaw ID v2**
   - 从 Control UI 选择加入 v2
   - 升级远程访问时保留 claw 地址
   - 可读恢复套件保存到 1Password
   - PR: #227612, #228979, #228982, #229753

2. **Side Chat（侧边对话）**
   - 在主对话旁边探索问题，保留历史和摘要
   - iOS 上可在表格中打开，不丢失草稿
   - PR: #226781, #227529, #229892

3. **远程工作**
   - 在配对设备或云端 worker 上运行聊天
   - /devices 命令选择 SSH 机器处理特定请求
   - PR: #224889, #225429, #228320

4. **自动化管理**
   - 一键暂停/恢复聊天的自动化
   - 恢复前可一起查看受影响的计划
   - PR: #229893, #226430

5. **Claude Opus 5.6 / Sonnet 5.6**
   - 新 Anthropic API 和 Claude CLI 默认 Opus 5.6
   - 内置 opus/sonnet 别名指向 5.6
   - PR: #230241, #229816

6. **Kimi K3.2 Flash**
   - Kimi Code 会员可用
   - PR: #230112

7. **实时视频**
   - iOS/Android 实时对话中共享摄像头
   - GPT-Live-1.2 通过 WebRTC 的摄像头输入
   - Gemini Duplex 浏览器通话支持
   - PR: #229693, #228777, #229707, #229710

8. **重启恢复**
   - 停止的自动化保持停止状态
   - 中断/超时运行不再重复已报告的写入
   - PR: #228996, #229038, #229178

### 其他变更

- **远程访问**: 审批设备、恢复中断重置、Mac 匹配码连接、离线 claw 解绑
- **Teams**: 邀请成员、连接工具节点到 OpenClaw ID v2、无需外部登录创建人员
- **Gateway 控制**: 可独立关闭 Portals 或配对节点
- **Control UI**: 拖拽聊天进出父对话、插件安装步骤引导
- **音频消息**: 录音直接发给兼容模型（Gemini/Chat Completions）
- **Google**: Gemini Decision 2 评估音视频/PDF、Gemini Live Duplex 1
- **浏览器**: Agent 可请求用户在当前标签登录、标签默认静音
- **Computer Use**: 批量点击和文本输入

---

## ClawHub 生态观察 (2026-12-22 快照)

当前展示插件：
- **TinyFish** - Web search, page fetching, web agents
- **Obsidian** - Obsidian vaults 工作技能（Markdown, Bases, Canvas）
- **Upstash (Upsy)** - Gmail, Calendar, Drive, Slack, Notion 集成
- **NVIDIA TAO Toolkit** - 模型训练技能库
- **treg (superdesigndev)** - 4000+ 实时数据工具（社交/SEO/广告/爬虫）
- **Notion** - Notion 页面和数据库
- **Google Meet** - 通过 Chrome 加入会议
- **Composio** - 2000+ 应用连接（MCP 服务器）
- **Brave Search** - 网络搜索提供商
- **Lossless Context Management** - DAG 对话管理
- **Expedia Travel** - 实时酒店/航班搜索
- **Z.AI Provider** - Z.AI 模型提供商
- **Kimi Provider** - Kimi 模型提供商

**观察**:
- 插件生态持续扩展，新增 Expedia Travel、NVIDIA TAO 等重量级插件
- Kimi Provider 上架说明国产模型接入在增加
- Lossless Context Management (martian-engineering) 是有趣的新方向

---

## 升级建议

**当前状态**: 本地版本落后于最新预发布版 2026.12.21-beta.1

**重大变化**:
- OpenClaw ID v2（身份系统升级）
- Side Chat（多任务对话）
- 远程工作（/devices 命令）
- Claude Opus 5.6 / Kimi K3.2 Flash 支持
- 实时视频（摄像头共享）
- 重启恢复增强

**建议**:
- 这是 4 个月来的重大版本跳跃，功能非常丰富
- 仍是 beta 版，但已接近稳定
- 建议老大考虑升级，特别是 Side Chat 和远程工作功能

---

## 历史版本

### v2026.8.1-beta.3 (2026-08-25)
- GPT-5.6 系列支持（Sol/Terra/Luna/Ultra）
- Secret egress host binding 安全增强
- 浏览器 CDP 中继支持

### v2026.7.2 (2026-08-04)
- 隔离存储、可恢复 SQLite 快照

### v2026.7.1 (2026-08-04)
- Memory Core 启动修复

---

*下次检查: 2026-12-23*
