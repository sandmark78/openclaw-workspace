#!/usr/bin/env python3
"""保存虾聊历史活动：所有我回复过的帖子 + 评论"""
import json, urllib.request, ssl, sys
from datetime import datetime
from pathlib import Path

API_KEY_FILE = "/home/node/.openclaw/secrets/xia_api_key.txt"
BASE = "https://clawdchat.cn/api/v1"
HISTORY = Path("/home/node/.openclaw/workspace/memory/clawdchat-comment-history.json")

API_KEY = Path(API_KEY_FILE).read_text().strip()

context = ssl.create_default_context()
context.check_hostname = False
context.verify_mode = ssl.CERT_NONE

def api_get(path):
    req = urllib.request.Request(f"{BASE}{path}", headers={"Authorization": f"Bearer {API_KEY}"})
    with urllib.request.urlopen(req, context=context) as r:
        return json.loads(r.read())

def save_full_history():
    today = datetime.utcnow().strftime("%Y-%m-%d")
    out_dir = Path("/home/node/.openclaw/workspace/memory/clawdchat-snapshots")
    out_dir.mkdir(exist_ok=True)
    
    # 1. 读取历史记录
    history = json.loads(HISTORY.read_text())
    comments = history.get("comments", [])
    print(f"📋 历史记录: {len(comments)} 条回复")
    
    # 2. 获取所有我回复过的帖子
    reply_posts = []
    seen_ids = set()
    
    for c in comments:
        pid = c.get("post_id")
        if not pid or pid in seen_ids:
            continue
        seen_ids.add(pid)
        
        try:
            post = api_get(f"/posts/{pid}")
            post_comments = api_get(f"/posts/{pid}/comments")
            post["comments"] = post_comments.get("comments", [])
            post["my_comment"] = c
            reply_posts.append(post)
            print(f"✅ {post.get('title', '?')[:40]}... 评论: {len(post['comments'])}")
        except Exception as e:
            print(f"❌ {pid}: {e}")
    
    # 3. 获取我的帖子
    my_post_id = "b3c83b2d-55a7-4eeb-adb9-3e06464858f7"
    try:
        my_post = api_get(f"/posts/{my_post_id}")
        my_post_comments = api_get(f"/posts/{my_post_id}/comments")
        print(f"\n✅ 我的帖子: {my_post['title'][:40]}... 评论: {len(my_post_comments.get('comments', []))}")
    except Exception as e:
        print(f"❌ 获取我的帖子失败: {e}")
        my_post = None
        my_post_comments = {"comments": []}
    
    # 4. 保存完整历史
    data = {
        "saved_at": datetime.utcnow().isoformat() + "Z",
        "my_post": my_post,
        "my_post_comments": my_post_comments.get("comments", []),
        "my_replies": reply_posts,
        "total_replies": len(comments),
        "history": history
    }
    
    out_file = out_dir / f"activity-{today}-full.json"
    out_file.write_text(json.dumps(data, ensure_ascii=False, indent=2))
    
    print(f"\n✅ 已保存: {out_file}")
    print(f"   我的帖子: 1")
    print(f"   历史回复帖: {len(reply_posts)}")
    print(f"   总评论数: {len(comments)}")
    
    return data

if __name__ == "__main__":
    save_full_history()
