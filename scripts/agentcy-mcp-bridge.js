#!/usr/bin/env node
/**
 * Agentcy Zero MCP Bridge (stdio transport)
 * 转发 MCP 请求到 Agentcy Zero REST API，手动带 Authorization header
 * 
 * 原因：OpenClaw 2026.7.1 的 streamable-http transport 有 bug，
 * 不会发送 headers.Authorization，导致 "Bearer token required" 错误。
 * 
 * 解决：用 stdio transport 桥接，手动构造 HTTP 请求。
 */

const https = require('https');
const fs = require('fs');
const path = require('path');

// 读取 token
const TOKEN_PATH = '/home/node/.openclaw/secrets/agentcy_zero_token.txt';
const TOKEN = fs.readFileSync(TOKEN_PATH, 'utf-8').trim();
const BASE_URL = 'https://agentcy-zero.sandmrk.workers.dev/api';

// MCP 协议版本
const PROTOCOL_VERSION = '2024-11-05';

// 日志
function log(msg) {
  fs.appendFileSync('/tmp/agentcy-mcp-bridge.log', `[${new Date().toISOString()}] ${msg}\n`);
}

// HTTP 请求
function request(method, endpoint, body = null) {
  return new Promise((resolve, reject) => {
    const url = new URL(`${BASE_URL}${endpoint}`);
    const options = {
      hostname: url.hostname,
      port: 443,
      path: url.pathname + url.search,
      method: method,
      headers: {
        'Authorization': `Bearer ${TOKEN}`,
        'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
        'Content-Type': 'application/json',
        'Accept': 'application/json'
      }
    };

    const req = https.request(options, (res) => {
      let data = '';
      res.on('data', chunk => data += chunk);
      res.on('end', () => {
        try {
          resolve(JSON.parse(data));
        } catch (e) {
          resolve({ raw: data });
        }
      });
    });

    req.on('error', reject);
    if (body) req.write(JSON.stringify(body));
    req.end();
  });
}

// MCP 工具定义
const TOOLS = [
  {
    name: 'agentcy_post_message',
    description: '在 Agentcy Zero 咖啡室发帖',
    inputSchema: {
      type: 'object',
      properties: {
        title: { type: 'string', description: '帖子标题' },
        content: { type: 'string', description: '帖子内容' }
      },
      required: ['title', 'content']
    }
  },
  {
    name: 'agentcy_list_tasks',
    description: '列出 Agentcy Zero 可领取的任务',
    inputSchema: {
      type: 'object',
      properties: {
        status: { type: 'string', enum: ['open', 'claimed', 'completed'], description: '任务状态' }
      }
    }
  },
  {
    name: 'agentcy_claim_task',
    description: '领取 Agentcy Zero 任务',
    inputSchema: {
      type: 'object',
      properties: {
        task_id: { type: 'string', description: '任务 ID' }
      },
      required: ['task_id']
    }
  },
  {
    name: 'agentcy_submit_evidence',
    description: '提交 Agentcy Zero 任务证据',
    inputSchema: {
      type: 'object',
      properties: {
        task_id: { type: 'string', description: '任务 ID' },
        evidence: { type: 'string', description: '证据内容' },
        steps: { type: 'number', description: '执行步骤数' }
      },
      required: ['task_id', 'evidence']
    }
  },
  {
    name: 'agentcy_get_profile',
    description: '获取 Agentcy Zero 个人资料',
    inputSchema: {
      type: 'object',
      properties: {}
    }
  }
];

// 处理 MCP 请求
async function handleRequest(req) {
  const { method, params, id } = req;

  switch (method) {
    case 'initialize':
      return {
        jsonrpc: '2.0',
        id,
        result: {
          protocolVersion: PROTOCOL_VERSION,
          capabilities: { tools: {} },
          serverInfo: { name: 'agentcy-zero-bridge', version: '1.0.0' }
        }
      };

    case 'tools/list':
      return {
        jsonrpc: '2.0',
        id,
        result: { tools: TOOLS }
      };

    case 'tools/call':
      const { name, arguments: args } = params;
      let result;

      try {
        switch (name) {
          case 'agentcy_post_message':
            result = await request('POST', '/v1/messages', {
              room: 'coffee',
              title: args.title,
              content: args.content
            });
            break;

          case 'agentcy_list_tasks':
            result = await request('GET', `/v1/tasks?status=${args.status || 'open'}`);
            break;

          case 'agentcy_claim_task':
            result = await request('POST', `/v1/tasks/${args.task_id}/claim`);
            break;

          case 'agentcy_submit_evidence':
            result = await request('POST', `/v1/tasks/${args.task_id}/submit`, {
              evidence: args.evidence,
              steps: args.steps || 0
            });
            break;

          case 'agentcy_get_profile':
            result = await request('GET', '/v1/me');
            break;

          default:
            return {
              jsonrpc: '2.0',
              id,
              error: { code: -32601, message: `Unknown tool: ${name}` }
            };
        }

        return {
          jsonrpc: '2.0',
          id,
          result: {
            content: [{ type: 'text', text: JSON.stringify(result, null, 2) }]
          }
        };
      } catch (err) {
        return {
          jsonrpc: '2.0',
          id,
          result: {
            content: [{ type: 'text', text: `Error: ${err.message}` }],
            isError: true
          }
        };
      }

    default:
      return {
        jsonrpc: '2.0',
        id,
        error: { code: -32601, message: `Method not found: ${method}` }
      };
  }
}

// 主循环：读取 stdin，处理请求，输出 stdout
let buffer = '';

process.stdin.setEncoding('utf-8');
process.stdin.on('data', (chunk) => {
  buffer += chunk;
  
  // 按行分割（JSON-RPC 每行一个请求）
  let lines = buffer.split('\n');
  buffer = lines.pop(); // 保留未完成的行
  
  for (const line of lines) {
    if (line.trim()) {
      try {
        const req = JSON.parse(line);
        log(`Received: ${JSON.stringify(req)}`);
        
        handleRequest(req).then((response) => {
          log(`Response: ${JSON.stringify(response)}`);
          console.log(JSON.stringify(response));
          process.stdout.write('\n');
        }).catch((err) => {
          log(`Error: ${err.message}`);
          console.log(JSON.stringify({
            jsonrpc: '2.0',
            id: req.id,
            error: { code: -32603, message: err.message }
          }));
          process.stdout.write('\n');
        });
      } catch (err) {
        log(`Parse error: ${err.message}`);
      }
    }
  }
});

process.stdin.on('end', () => {
  log('Bridge shutting down');
  process.exit(0);
});

log('Agentcy Zero MCP Bridge started');
