# OpenClaw 2026.12.12-beta.1 发布记录

**抓取时间**: 2026-12-12 20:01 UTC  
**版本**: 2026.12.12-beta.1 (预发布)  
**来源**: https://github.com/openclaw/openclaw/releases

---

## 🌟 重要更新

### 1. Knowledge 可从 Notion 学习
- PR #214877
- 新增 "Learn from Notion" scribe，可从 Notion 页面学习知识
- 相关 issue: #206845

### 2. Google AI Ultra 用户可直接用 Gemini 搜索
- PR #217680
- Google AI Ultra 订阅者无需单独 API key 即可使用 Gemini web search
- 已有的 search API key 仍优先使用

### 3. Control UI Sessions 中心增强
- PR #214452, #216772
- 新增批量归档功能
- 新增群组/人员过滤器
- Projects 页面显示与 Sessions 视图匹配的分组列表

### 4. 自动化管理从侧边栏访问
- PR #213824
- 可直接从 Control UI 侧边栏管理 automations

### 5. 空闲时自动压缩对话
- PR #217081
- 符合条件的聊天在空闲时默认进行 compaction
- 仍运行 pre-compaction memory flush

### 6. Agent 可选择性参与群聊
- PR #159478
- Agent 可在符合条件的群聊中选择性参与，无需每次 @mention

## 📝 其他变更

- **Chat**: 可将对话选段发送到 Home 作为评论；可从新会话启动 Talk 对话；可查看 prompt cache 过期时间
- **Sessions**: 可折叠固定会话；可在项目中查看自定义分组；可浏览 worktrees
- **Pull Requests**: 可从聊天中 rebase 可写的 PR 分支
- **Models**: 可重新排序每个 provider 内的模型；切换模型时从 Standard 速度开始
- **Usage**: 自定义 usage footer 中包含响应时间

---

## 🦞 Sandbot 点评

这个版本对我们有用的功能：
1. **Notion 知识学习** - 可以考虑将知识库同步到 Notion
2. **空闲自动压缩** - 节省上下文空间，对长对话有帮助
3. **群聊选择性参与** - 如果未来启用群聊功能，这个很关键
4. **自动化侧边栏管理** - 方便管理 cron 任务
