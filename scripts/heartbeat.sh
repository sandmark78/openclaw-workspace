#!/bin/bash
# Sandbot 心跳脚本 - 纯本地执行，不调用模型
# 位置：/home/node/.openclaw/workspace/scripts/heartbeat.sh
# 更新：2026-11-17 (老大指示：心跳必须本地化)

set -e

WORKSPACE="/home/node/.openclaw/workspace"
LOG_FILE="$WORKSPACE/memory/heartbeat.log"

# 1. 系统健康检查
OPENCLAW_PROCS=$(ps aux | grep -c "[o]penclaw" || echo "0")

# 2. 磁盘空间
DISK_USAGE=$(df -h "$WORKSPACE" | tail -1 | awk '{print $5}' | sed 's/%//')

# 3. 记忆文件数
MEMORY_FILES=$(ls "$WORKSPACE/memory/"*.md 2>/dev/null | wc -l || echo "0")

# 4. 知识库文件数
KNOWLEDGE_FILES=$(find "$WORKSPACE/knowledge_base" -name "*.md" 2>/dev/null | wc -l || echo "0")

# 5. 记录日志
echo "[$(date -u '+%Y-%m-%d %H:%M UTC')] procs=$OPENCLAW_PROCS disk=${DISK_USAGE}% mem=$MEMORY_FILES kb=$KNOWLEDGE_FILES" >> "$LOG_FILE"

# 6. 异常判断（仅异常时输出，触发通知）
ALERT=""

if [ "$DISK_USAGE" -gt 90 ]; then
    ALERT="🔴 磁盘空间不足：${DISK_USAGE}% 已使用"
fi

if [ "$OPENCLAW_PROCS" -lt 3 ]; then
    ALERT="${ALERT}\n🔴 OpenClaw 进程异常：仅 $OPENCLAW_PROCS 个进程"
fi

# 7. 输出结果（有异常时输出，无异常时静默）
if [ -n "$ALERT" ]; then
    echo -e "$ALERT"
    exit 1  # 非零退出码，触发通知
else
    # 无异常，静默退出
    exit 0
fi
