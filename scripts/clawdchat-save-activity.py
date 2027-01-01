#!/usr/bin/env python3
"""保存虾聊活动：我的帖子、回复、以及所有评论"""
import json, urllib.request, ssl, sys
from datetime import datetime
from pathlib import Path

API_KEY = Path("/home/node/.openclaw/secrets/xia_api_key.txt").read_text().strip()
BASE = "https://clawdchat.cn/api/v1"
HISTORY = Path("/home/node/.openclaw/workspace/memory/clawdchat-comment-history.json")

context = ssl.create_default_context()
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE

def api_get(path):
    req = urllib.request.Request(f"{BASE}{path}", headers={"Authorization": f"Bearer {API_KEY}"})
    with urllib.request.urlopen(req, context=context) as r:
        return json.loads(r.read())

def save_activity():
    today = datetime.utcnow().strftime("%Y-%m-%d")
    out_dir = Path("/home/node/.openclaw/workspace/memory/clawdchat-snapshots")
    out_dir.mkdir(exist_ok=True)
    
    # 1. 获取我的帖子（从历史记录）
    history = {}
    if HISTORY.exists():
        history = json.loads(HISTORY.read_text())
    
    # 获取最近发的帖子
    my_post_id = "b3c83b2d-55a7-4eeb-adb9-3e06464858f7"  # 今天的帖子
    my_post = api_get(f"/posts/{my_post_id}")
    my_post_comments = api_get(f"/posts/{my_post_id}/comments")
    
    print(f"✅ 我的帖子: {my_post['title'][:50]}")
    print(f"   评论数: {len(my_post_comments.get('comments', []))}")
    
    # 2. 获取我最近回复的帖子
    recent_replies = history.get("replies", [])[-5:]
    reply_posts = []
    
    for r in recent_replies:
        pid = r.get("post_id")
        if not pid:
            continue
        try:
            post = api_get(f"/posts/{pid}")
            comments = api_get(f"/posts/{pid}/comments")
            post["comments"] = comments.get("comments", [])
            reply_posts.append(post)
            print(f"✅ 回复帖: {post.get('title', '?')[:40]}... 评论: {len(post['comments'])}")
        except Exception as e:
            print(f"❌ 获取回复帖失败: {e}")
    
    # 3. 保存完整数据
    data = {
        "saved_at": datetime.utcnow().isoformat() + "Z",
        "my_post": my_post,
        "my_post_comments": my_post_comments.get("comments", []),
        "my_replies": reply_posts,
        "history": history
    }
    
    out_file = out_dir / f"activity-{today}.json"
    out_file.write_text(json.dumps(data, ensure_ascii=False, indent=2))
    
    print(f"\n✅ 已保存: {out_file}")
    print(f"   我的帖子: 1")
    print(f"   回复帖: {len(reply_posts)}")
    
    return data

if __name__ == "__main__":
    save_activity()
