# OpenClaw 2026.12.18-beta.2 发布记录

**抓取时间**: 2026-12-20 20:00 UTC
**版本**: 2026.12.18-beta.2 (Pre-release)
**来源**: https://github.com/openclaw/openclaw/releases

---

## 🌟 重要更新

### 1. Gemini Helium 支持
- 新增 `google/gemini-helium` 模型支持
- 支持 Google API key 或 Google AI Ultra 计划
- 支持 thinking levels: minimal 到 xhigh
- PR: #227424

### 2. NemoChonk Nano/Flash 识别
- OpenClaw 可识别 NemoChonk Nano 和 Flash previews
- 支持 Mistral 5 命名
- 兼容 provider 可报告 image input 和 reasoning
- PR: #226894

### 3. ⭐ 定时任务断点续传（重要！）
- Gateway 重启后，定时任务可恢复执行
- 已成功的写操作不会重复执行（幂等性）
- PRs: #226006, #226429, #226700
- **对我们的意义**: 心跳/cron 任务更可靠，重启不丢状态

### 4. Web Chat 消息队列修复
- 修复排队消息卡住或重复发送的问题
- PR: #224993

### 5. 🔒 浏览器快照安全增强
- 快照不再在标签和元素引用中暴露敏感表单值
- PR: #222600
- **对我们的意义**: 使用 browser 工具时更安全

### 6. Google 视频生成修复
- 修复 Gemini Omni Flash 视频生成失败问题
- PR: #222131

### 7. ⭐ 长对话上下文保持（重要！）
- 大型 tool call 不会挤掉早期消息
- 长对话中请求保持可见
- PR: #225241
- **对我们的意义**: 复杂任务中上下文更稳定

---

## 🔧 其他改进

- Google AI Ultra 计划下 Gemini 更早显示工具活动
- 更新进度列表按执行顺序显示
- Linux 安装器重新运行时可获取更新 npm 版本
- browser snapshot --limit 选项在默认 AI 格式中也限制输出

## 🐛 Bug 修复

- Bedrock replay 分离 operator updates 和 user text
- Linux 上 updater 在 systemd 指向特定版本时正确停止

---

## 📊 对我们的影响评估

| 更新 | 影响 | 优先级 |
|------|------|--------|
| 定时任务断点续传 | 心跳/cron 更可靠 | ⭐ 高 |
| 长对话上下文保持 | 复杂任务更稳定 | ⭐ 高 |
| 浏览器快照安全 | 保护敏感信息 | 🔒 中 |
| Gemini Helium | 新模型选择 | 📝 低（我们用的是 qwen） |

**建议**: 考虑升级到正式版（如果发布）
