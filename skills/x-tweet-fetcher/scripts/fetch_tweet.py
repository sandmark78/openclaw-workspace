#!/usr/bin/env python3
"""
X Tweet Fetcher - Fetch tweets from X/Twitter without login or API keys.
Primary: FxTwitter API (api.fxtwitter.com)
Fallback: vxtwitter API (api.vxtwitter.com) for compatibility
Zero dependencies, zero configuration.
"""

import json
import re
import sys
import argparse
import urllib.request
import urllib.error
from typing import Optional, Dict, Any, List


# Supported URL patterns
URL_PATTERNS = [
    r'(?:https?://)?(?:x\.com|twitter\.com)/(\w+)/status/(\d+)',
    r'(?:https?://)?(?:www\.)?(?:x\.com|twitter\.com)/(\w+)/status/(\d+)',
    r'(?:https?://)?(?:fxtwitter\.com|vxtwitter\.com)/(\w+)/status/(\d+)',
]


def parse_tweet_url(url: str) -> tuple:
    """Extract username and tweet_id from X/Twitter URL."""
    for pattern in URL_PATTERNS:
        match = re.search(pattern, url)
        if match:
            return match.group(1), match.group(2)
    raise ValueError(f"Cannot parse tweet URL: {url}")


def http_get_json(url: str, timeout: int = 15) -> Dict[str, Any]:
    """Make HTTP GET request and return JSON response."""
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; TweetFetcher/2.0)",
        "Accept": "application/json",
    }
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        content = resp.read().decode()
        if not content.strip():
            raise Exception("Empty response from API")
        return json.loads(content)


def fetch_from_fxtwitter(username: str, tweet_id: str) -> Dict[str, Any]:
    """Fetch tweet from FxTwitter API (primary)."""
    api_url = f"https://api.fxtwitter.com/{username}/status/{tweet_id}"
    data = http_get_json(api_url)
    
    if data.get("code") != 200:
        raise Exception(f"FxTwitter returned code {data.get('code')}: {data.get('message', 'Unknown')}")
    
    return data


def fetch_from_vxtwitter(username: str, tweet_id: str) -> Dict[str, Any]:
    """Fetch tweet from vxtwitter API (fallback)."""
    api_url = f"https://api.vxtwitter.com/{username}/status/{tweet_id}"
    try:
        data = http_get_json(api_url)
    except Exception as e:
        raise Exception(f"vxtwitter request failed: {str(e)}")
    
    # vxtwitter uses different response format
    if not isinstance(data, dict) or "text" not in data:
        raise Exception("vxtwitter returned invalid response")
    
    # Normalize to fxtwitter format for compatibility
    return {
        "code": 200,
        "tweet": {
            "text": data.get("text", ""),
            "created_at": data.get("created_at", ""),
            "author": {
                "name": data.get("user_name", ""),
                "screen_name": data.get("user_screen_name", username),
                "avatar_url": data.get("user_profile_image_url", ""),
            },
            "likes": data.get("likes", 0),
            "retweets": data.get("retweets", 0),
            "replies": data.get("replies", 0),
            "views": data.get("views", 0),
            "lang": data.get("lang", ""),
            "possibly_sensitive": data.get("possibly_sensitive", False),
            "media": data.get("media", {}),
            "quote": data.get("quote"),
        },
        "_source": "vxtwitter"
    }


def extract_media_info(media: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Extract media URLs and metadata."""
    result = []
    
    # Photos
    for photo in media.get("photos", []):
        result.append({
            "type": "photo",
            "url": photo.get("url", ""),
            "width": photo.get("width", 0),
            "height": photo.get("height", 0),
        })
    
    # Videos
    for video in media.get("videos", []):
        result.append({
            "type": video.get("type", "video"),
            "url": video.get("url", ""),
            "thumbnail_url": video.get("thumbnail_url", ""),
            "width": video.get("width", 0),
            "height": video.get("height", 0),
            "duration": video.get("duration", 0),
        })
    
    return result


def extract_article(article: Dict[str, Any]) -> Dict[str, Any]:
    """Extract X Article (long-form content) from tweet data."""
    article_data = {
        "title": article.get("title", ""),
        "preview_text": article.get("preview_text", ""),
        "created_at": article.get("created_at", ""),
    }
    
    content = article.get("content", {})
    blocks = content.get("blocks", [])
    
    if blocks:
        full_text = "\n\n".join(
            b.get("text", "") for b in blocks if b.get("text", "")
        )
        article_data["full_text"] = full_text
        article_data["word_count"] = len(full_text.split())
        article_data["char_count"] = len(full_text)
    
    return article_data


def fetch_tweet(url: str, use_fallback: bool = True) -> Dict[str, Any]:
    """
    Fetch tweet text, stats, quotes, media, and full article content.
    Tries FxTwitter first, falls back to vxtwitter if available.
    """
    username, tweet_id = parse_tweet_url(url)
    result = {
        "url": url,
        "username": username,
        "tweet_id": tweet_id,
        "_source": None,
    }
    
    errors = []
    
    # Try FxTwitter (primary)
    try:
        data = fetch_from_fxtwitter(username, tweet_id)
        result["_source"] = "fxtwitter"
    except Exception as e:
        errors.append(f"FxTwitter: {str(e)}")
        data = None
        
        # Try fallback
        if use_fallback:
            try:
                data = fetch_from_vxtwitter(username, tweet_id)
                result["_source"] = "vxtwitter"
            except Exception as e2:
                errors.append(f"vxtwitter: {str(e2)}")
    
    if data is None:
        result["error"] = "All fetch methods failed"
        result["errors"] = errors
        return result
    
    tweet = data.get("tweet", {})
    
    # Build tweet data
    tweet_data = {
        "text": tweet.get("text", ""),
        "author": tweet.get("author", {}).get("name", ""),
        "screen_name": tweet.get("author", {}).get("screen_name", username),
        "likes": tweet.get("likes", 0),
        "retweets": tweet.get("retweets", 0),
        "bookmarks": tweet.get("bookmarks", 0),
        "views": tweet.get("views", 0),
        "replies_count": tweet.get("replies", 0),
        "created_at": tweet.get("created_at", ""),
        "is_note_tweet": tweet.get("is_note_tweet", False),
        "lang": tweet.get("lang", ""),
        "source": tweet.get("source", ""),
    }
    
    # Include quote tweet if present
    if tweet.get("quote"):
        qt = tweet["quote"]
        tweet_data["quote"] = {
            "text": qt.get("text", ""),
            "author": qt.get("author", {}).get("name", ""),
            "screen_name": qt.get("author", {}).get("screen_name", ""),
            "likes": qt.get("likes", 0),
            "retweets": qt.get("retweets", 0),
            "views": qt.get("views", 0),
        }
    
    # Extract media
    media = tweet.get("media", {})
    if media:
        tweet_data["media"] = extract_media_info(media)
    
    # Extract X Article (long-form content)
    article = tweet.get("article")
    if article:
        tweet_data["article"] = extract_article(article)
        tweet_data["is_article"] = True
    else:
        tweet_data["is_article"] = False
    
    # Poll data
    if tweet.get("poll"):
        poll = tweet["poll"]
        tweet_data["poll"] = {
            "choices": poll.get("choices", []),
            "total_votes": poll.get("total_votes", 0),
            "ends_at": poll.get("ends_at", ""),
        }
    
    result["tweet"] = tweet_data
    return result


def format_text_output(result: Dict[str, Any]) -> str:
    """Format tweet data as human-readable text."""
    if result.get("error"):
        return f"Error: {result['error']}"
    
    tweet = result.get("tweet", {})
    if not tweet:
        return "No tweet data available"
    
    lines = []
    
    # Header
    author = tweet.get("author", "Unknown")
    screen_name = tweet.get("screen_name", result.get("username", ""))
    lines.append(f"@{screen_name} ({author})")
    lines.append(f"Posted: {tweet.get('created_at', 'Unknown')}")
    lines.append("")
    
    # Article or regular tweet
    if tweet.get("is_article") and tweet.get("article", {}).get("full_text"):
        article = tweet["article"]
        lines.append(f"📄 X Article: {article.get('title', 'Untitled')}")
        lines.append(f"   Words: {article.get('word_count', 0)}")
        lines.append("")
        lines.append(article["full_text"])
    else:
        lines.append(tweet.get("text", ""))
    
    # Quote tweet
    if tweet.get("quote"):
        qt = tweet["quote"]
        lines.append("")
        lines.append(f"── Quoting @{qt.get('screen_name', '')} ({qt.get('author', '')}) ──")
        lines.append(qt.get("text", ""))
    
    # Stats
    lines.append("")
    stats = []
    if tweet.get("likes"):
        stats.append(f"❤️ {tweet['likes']}")
    if tweet.get("retweets"):
        stats.append(f"🔁 {tweet['retweets']}")
    if tweet.get("replies_count"):
        stats.append(f"💬 {tweet['replies_count']}")
    if tweet.get("views"):
        stats.append(f"👁️ {tweet['views']}")
    if stats:
        lines.append(" | ".join(stats))
    
    # Media
    if tweet.get("media"):
        lines.append("")
        for m in tweet["media"]:
            if m.get("type") == "photo":
                lines.append(f"📷 Photo: {m.get('url', '')}")
            elif m.get("type") in ("video", "gif"):
                lines.append(f"🎥 Video: {m.get('url', '')}")
    
    # Poll
    if tweet.get("poll"):
        poll = tweet["poll"]
        lines.append("")
        lines.append(f"📊 Poll ({poll.get('total_votes', 0)} votes):")
        for choice in poll.get("choices", []):
            lines.append(f"  • {choice.get('label', '')} ({choice.get('percentage', 0)}%)")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Fetch tweets from X/Twitter without login or API keys"
    )
    parser.add_argument("--url", "-u", required=True, help="Tweet URL (x.com, twitter.com, fxtwitter.com, vxtwitter.com)")
    parser.add_argument("--pretty", "-p", action="store_true", help="Pretty print JSON")
    parser.add_argument("--text-only", "-t", action="store_true", help="Print human-readable text output")
    parser.add_argument("--no-fallback", action="store_true", help="Disable fallback to vxtwitter")
    parser.add_argument("--media-only", action="store_true", help="Print only media URLs")
    
    args = parser.parse_args()
    
    result = fetch_tweet(args.url, use_fallback=not args.no_fallback)
    
    if args.media_only:
        media = result.get("tweet", {}).get("media", [])
        for m in media:
            print(m.get("url", ""))
    elif args.text_only:
        print(format_text_output(result))
        if result.get("error"):
            sys.exit(1)
    else:
        indent = 2 if args.pretty else None
        print(json.dumps(result, ensure_ascii=False, indent=indent))
        if result.get("error"):
            sys.exit(1)


if __name__ == "__main__":
    main()
