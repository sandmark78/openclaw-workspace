# OpenClaw 生态快照 - 2026-12-09

## 新版本发现

### 2026.12.6-beta.3（预发布）⭐ 新
- **来源**: https://github.com/openclaw/openclaw/releases
- **状态**: Pre-release

#### 关键更新
1. **会话可靠性提升**
   - 新云会话保留首个排队 turn
   - 子任务等待在请求者完成后关闭
   - 大会话列表返回完整页面
   - PR: #214186, #213880, #212095

2. **安装和更新更可靠**
   - Git 安装验证请求的 commit
   - npm 安装保持在选定 registry 和 beta 版本
   - 第二个 OpenClaw 安装不再导致误报更新拒绝
   - PR: #212160, #212158, #212575, #212572, #213188, #213510, #213501

3. **Gateway 和 ACP 安全**
   - 强制配置策略对直接工具调用生效
   - HTTP 和 WebSocket 启动就绪等待
   - ACP agent 启动时保留会话权限
   - PR: #213861, #212870, #212753, #212871, #214165

4. **Channel 命令和审批**
   - mention labels 不再改变命令行为
   - 严格问题所有权
   - 防止 agent reactions 误批准 WhatsApp 请求
   - Google Chat 审批卡发送到请求的 space 和 thread
   - PR: #214012, #213100, #213411, #214329

5. **Discord 和 Buzz**
   - 队列中的 Discord 回复保留在新 thread 中
   - Buzz 回复在流量高峰时保持移动
   - PR: #213754, #213745, #213839

6. **语音通话**
   - 经典回复中保留已保存的会话权限
   - 主机时钟回拨时保持已结束通话关闭
   - PR: #214157, #209821, #209805

7. **提醒和跟进**
   - 投递超时时不再重新运行已保存的提醒
   - 转向失败时记录已接受的跟进
   - 保留定时运行的发送者权限
   - PR: #213943, #213120, #212986, #213765

### 上次记录版本
- 2026.12.4（稳定版）- 2026-12-04 发布
- 2026.12.1-beta.4 - 之前记录

## ClawHub 新插件（2026-12-09 发现）

### 新上架
1. **Upsy @upstash** - Gmail、Calendar、Drive、Slack、Notion 等集成
2. **NVIDIA TAO Toolkit @nvidia** - NVIDIA TAO 技能库，模型训练相关
3. **treg @superdesigndev** - 4000+ 实时数据工具（enrichment, social, SEO, ads, scraping）
4. **Expedia Travel @expediagroup** - 酒店和航班搜索
5. **Z.AI OpenClaw provider @openclaw** - Z.AI 模型提供商
6. **OpenClaw Kimi Coding Provider @openclaw** - Kimi 编程模型提供商
7. **Composio @composio** - 连接 1000+ 应用
8. **Lossless Context Management @martian-engineering** - DAG 会话摘要压缩

### 热门插件下载量（部分）
- WhatsApp: 224k
- Codex: 88.1k
- Matrix: 58.5k
- DeepSeek Provider: 55.8k
- DuckDuckGo: 48.9k
- llama.cpp Provider: 37.3k
- Brave: 33.9k
- Parallel: 28.1k
- Memory LanceDB: 26.8k
- Discord: 26.6k
- Lobster: 22.3k（我们的工作流工具）
- Tavily: 22.1k
- SearXNG: 22.2k
- chrome-openclaw-sider: 21.1k
- tokenjuice: 21.2k
- Gen Sage (ADR): 20.7k

## OpenClaw Foundation
- openclaw.org 正常运行
- 定位：独立 501(c)(3) 非营利组织
- 口号："Bringing people closer to AI"
- 原则：开源、中立、个人所有

## 升级建议
- 当前本地版本：2026.7.1
- 最新稳定版：2026.12.4
- 最新预发布：2026.12.6-beta.3
- 2026.12.6-beta.3 的会话可靠性和安装改进有价值
- 建议等稳定版再升级

## 对我们的价值
1. **会话可靠性** - 对 cron 任务和子 agent 有帮助
2. **安装改进** - 下次升级更放心
3. **Lobster 插件** - 22.3k 下载，社区认可
4. **新模型提供商** - Z.AI、Kimi Coding 可扩展模型选择
