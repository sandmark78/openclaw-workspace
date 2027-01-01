#!/bin/bash
# 心跳检查脚本 - 纯本地执行

# 1. 系统健康检查
OPENCLAW_PROCS=$(ps aux | grep -c "[o]penclaw")

# 2. 磁盘空间
DISK_USAGE=$(df -h /home/node/.openclaw/workspace 2>/dev/null | tail -1 | awk '{print $5}' | sed 's/%//')

# 3. Gateway 可访问性
GATEWAY_STATUS=$(curl -s -o /dev/null -w "%{http_code}" http://localhost:18789/ 2>/dev/null || echo "000")

# 4. 记忆文件数
MEMORY_FILES=$(ls /home/node/.openclaw/workspace/memory/*.md 2>/dev/null | wc -l)

# 5. 异常判断
ABNORMAL=false
REASONS=""

if [ "$DISK_USAGE" -gt 90 ] 2>/dev/null; then
    ABNORMAL=true
    REASONS="${REASONS}磁盘使用 ${DISK_USAGE}% (>90%)\n"
fi

if [ "$OPENCLAW_PROCS" -lt 3 ] 2>/dev/null; then
    ABNORMAL=true
    REASONS="${REASONS}OpenClaw 进程数 ${OPENCLAW_PROCS} (<3)\n"
fi

if [ "$GATEWAY_STATUS" != "200" ]; then
    ABNORMAL=true
    REASONS="${REASONS}Gateway 不可访问 (HTTP ${GATEWAY_STATUS})\n"
fi

# 6. 输出结果
if [ "$ABNORMAL" = true ]; then
    echo "ABNORMAL"
    echo -e "$REASONS"
    exit 1
else
    echo "OK"
    exit 0
fi
