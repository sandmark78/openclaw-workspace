# OpenClaw 2026.12.18-beta.2 发布记录

**抓取时间**: 2026-12-19 20:00 UTC
**来源**: https://github.com/openclaw/openclaw/releases

---

## 🆕 重要更新

### 1. Gemini Helium 支持
- 使用 `google/gemini-helium` 模型
- 需要 Google API key 或 Google AI Ultra 计划
- 支持 thinking levels: minimal → xhigh
- PR: #227424

### 2. NemoChonk Nano/Flash 识别
- 支持 Mistral 5 命名
- 兼容 provider 可报告图像输入和推理能力
- PR: #226894

### 3. ⭐ 定时任务断点续传（对我们有用！）
- Gateway 重启后，定时任务可恢复执行，不重复已成功的写入
- PR: #226006, #226429, #226700
- **意义**: 心跳/cron 任务更稳定，重启不丢数据

### 4. Web Chat 消息队列修复
- 排队消息不再卡住或重复发送
- PR: #224993

### 5. 浏览器快照安全增强
- 敏感表单值不再出现在标签和元素引用中
- PR: #222600

### 6. Google 视频生成修复
- 选择 Gemini Omni Flash 时恢复正常
- PR: #222131

### 7. ⭐ 长对话上下文保持（对我们有用！）
- 大型工具调用不再挤掉早期消息
- PR: #225241
- **意义**: 我们的 1M 上下文场景下更稳定

---

## 🔧 其他改进

- Google AI Ultra 计划下 Gemini 更早显示工具活动
- 更新进度按顺序列出步骤，拒绝更新时显示具体 key 名
- Linux 安装器重新运行时可获取更新 npm 版本
- browser snapshot --limit 选项在默认 AI 格式下也限制输出
- Bedrock replay 修复（operator updates 与 user text 分离）
- Linux updater 在 systemd 指向特定版本时先停止再更新

---

## 📊 对我们的影响

| 功能 | 影响 | 优先级 |
|------|------|--------|
| 定时任务断点续传 | 心跳/cron 更稳定 | ⭐ 高 |
| 长对话上下文保持 | 1M 场景更可靠 | ⭐ 高 |
| Gemini Helium | 新模型选择 | 中 |
| 浏览器安全增强 | 隐私保护 | 中 |

---

## 🎯 建议行动

1. **关注稳定版发布** - beta 阶段暂不升级
2. **断点续传功能** - 稳定版发布后可提升 cron 可靠性
3. **长对话保持** - 验证我们的大上下文场景是否受益
