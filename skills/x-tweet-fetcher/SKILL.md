---
name: x-tweet-fetcher
description: >
  Fetch tweets from X/Twitter without login or API keys.
  Supports regular tweets, long tweets, quoted tweets, media, polls, and full X Articles.
  Uses FxTwitter API with vxtwitter fallback. Zero dependencies, zero configuration.
version: "2.0.0"
---

# X Tweet Fetcher

Fetch tweets from X/Twitter without authentication. Uses FxTwitter API with automatic fallback.

## What It Can Fetch

| Content Type | Support |
|-------------|---------|
| Regular tweets | ✅ Full text + stats |
| Long tweets (Twitter Blue) | ✅ Full text |
| X Articles (long-form) | ✅ Complete article text |
| Quoted tweets | ✅ Included |
| Stats (likes/RT/views) | ✅ Included |
| Photos | ✅ URLs + dimensions |
| Videos/GIFs | ✅ URLs + duration |
| Polls | ✅ Choices + vote counts |
| Translations | ✅ Via API parameter |

## API Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    Tweet Fetcher Flow                        │
├─────────────────────────────────────────────────────────────┤
│                                                              │
│  User URL ──► Parse ──► Try FxTwitter API                   │
│                            │                                 │
│                            ├─ Success? ──► Return data       │
│                            │                                 │
│                            └─ Failed? ──► Try vxtwitter API │
│                                              │               │
│                                              ├─ Success? ──► Return data
│                                              │               │
│                                              └─ Failed? ──► Error
│                                                              │
└─────────────────────────────────────────────────────────────┘
```

### API Endpoints

| Service | Endpoint | Rate Limit | Notes |
|---------|----------|------------|-------|
| **FxTwitter** (primary) | `api.fxtwitter.com` | 1000 req/min/IP | Full features, articles |
| **vxtwitter** (fallback) | `api.vxtwitter.com` | Unknown | Basic tweet data |

Both APIs are free, no API key required.

## Usage

### CLI

```bash
# JSON output
python3 scripts/fetch_tweet.py --url "https://x.com/user/status/123456"

# Pretty JSON
python3 scripts/fetch_tweet.py --url "https://x.com/user/status/123456" --pretty

# Human-readable text
python3 scripts/fetch_tweet.py --url "https://x.com/user/status/123456" --text-only

# Media URLs only (for downloading)
python3 scripts/fetch_tweet.py --url "https://x.com/user/status/123456" --media-only

# Disable fallback (FxTwitter only)
python3 scripts/fetch_tweet.py --url "https://x.com/user/status/123456" --no-fallback
```

### From Agent Code

```python
from scripts.fetch_tweet import fetch_tweet

result = fetch_tweet("https://x.com/user/status/123456")

if result.get("error"):
    print(f"Failed: {result['error']}")
else:
    tweet = result["tweet"]
    
    # Basic info
    print(f"@{tweet['screen_name']}: {tweet['text']}")
    print(f"Likes: {tweet['likes']} | Views: {tweet['views']}")
    
    # X Article (long-form)
    if tweet.get("is_article"):
        article = tweet["article"]
        print(f"\n📄 {article['title']}")
        print(article["full_text"])
    
    # Media
    for media in tweet.get("media", []):
        if media["type"] == "photo":
            print(f"📷 {media['url']}")
        elif media["type"] in ("video", "gif"):
            print(f"🎥 {media['url']}")
    
    # Poll
    if tweet.get("poll"):
        poll = tweet["poll"]
        print(f"\n📊 Poll ({poll['total_votes']} votes):")
        for choice in poll["choices"]:
            print(f"  {choice['label']}: {choice['percentage']}%")
```

### Supported URL Formats

```
https://x.com/username/status/1234567890
https://twitter.com/username/status/1234567890
https://fxtwitter.com/username/status/1234567890
https://vxtwitter.com/username/status/1234567890
```

## Output Format

```json
{
  "url": "https://x.com/user/status/123",
  "username": "user",
  "tweet_id": "123",
  "_source": "fxtwitter",
  "tweet": {
    "text": "Tweet content...",
    "author": "Display Name",
    "screen_name": "username",
    "likes": 100,
    "retweets": 50,
    "bookmarks": 25,
    "views": 10000,
    "replies_count": 30,
    "created_at": "Mon Jan 01 12:00:00 +0000 2026",
    "is_note_tweet": false,
    "is_article": true,
    "lang": "en",
    "source": "Twitter for iPhone",
    "article": {
      "title": "Article Title",
      "full_text": "Complete article content...",
      "word_count": 4847,
      "char_count": 27705
    },
    "media": [
      {
        "type": "photo",
        "url": "https://pbs.twimg.com/...",
        "width": 1920,
        "height": 1080
      }
    ],
    "quote": {
      "text": "Quoted tweet...",
      "author": "Other User",
      "screen_name": "otheruser",
      "likes": 10
    },
    "poll": {
      "choices": [
        {"label": "Option A", "count": 100, "percentage": 60.0},
        {"label": "Option B", "count": 67, "percentage": 40.0}
      ],
      "total_votes": 167,
      "ends_at": "2026-01-02T12:00:00Z"
    }
  }
}
```

## Requirements

- Python 3.7+
- No external packages (stdlib only)
- No API keys
- No login required
- Internet access (for API calls)

## How It Works

1. **URL Parsing**: Extracts username and tweet ID from various X/Twitter URL formats
2. **Primary Fetch**: Tries FxTwitter API (`api.fxtwitter.com`)
3. **Fallback**: If FxTwitter fails, tries vxtwitter API (`api.vxtwitter.com`)
4. **Data Extraction**: Parses tweet text, stats, media, articles, quotes, polls
5. **Article Reassembly**: X Articles come as structured blocks, reassembled into full text

## Error Handling

| Error Code | Meaning | Action |
|------------|---------|--------|
| 200 | Success | - |
| 401 | PRIVATE_TWEET | Tweet is private/protected |
| 404 | NOT_FOUND | Tweet deleted or invalid ID |
| 500 | API_FAIL | API error, try again later |

## Limitations

- Cannot fetch reply threads (only reply counts available via `replies_count`)
- Cannot fetch deleted or private tweets
- Rate limits depend on API service availability
- Fallback (vxtwitter) has limited features (no articles)

## Migration Notes (v1 → v2)

| Feature | v1 | v2 |
|---------|----|----|
| API | FxTwitter only | FxTwitter + vxtwitter fallback |
| Media extraction | Basic | Full (photos, videos, GIFs) |
| Poll support | No | ✅ Yes |
| URL formats | x.com, twitter.com | + fxtwitter.com, vxtwitter.com |
| Error handling | Single API | Multi-source with fallback |
| Output | JSON only | JSON + text + media-only |

## File Structure

```
skills/x-tweet-fetcher/
├── SKILL.md              (this file)
└── scripts/
    └── fetch_tweet.py    (single file, zero deps)
```

## Credits

- [FxTwitter/FxEmbed](https://github.com/FxEmbed/FxEmbed) - Primary API
- [vxtwitter](https://github.com/dangeredwolf/vxtwitter) - Fallback API
