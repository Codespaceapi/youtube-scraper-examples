"""Compare channels: how often they post, average views, and their top videos (last 30 days).

Usage:  python 09_competitor_report.py @3blue1brown @veritasium https://www.youtube.com/@kurzgesagt
Output: output/competitors.csv and a short summary in the terminal.
"""
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone

from common import VIDEOS, report, run_actor, save_csv, split_rows

channels = sys.argv[1:] or ["@3blue1brown", "@veritasium"]
urls = [c if c.startswith("http") else f"https://www.youtube.com/{c.lstrip('/')}" for c in channels]

rows = run_actor(
    VIDEOS,
    {"startUrls": [{"url": u} for u in urls], "maxResults": 100, "oldestPostDate": "30 days"},
    max_cost_usd=5,
)
report(rows)
good, _, _ = split_rows(rows)

by_channel: dict[str, list[dict]] = defaultdict(list)
for v in good:
    by_channel[v.get("channelName") or "?"].append(v)

summary = []
for name, vids in by_channel.items():
    views = [v.get("viewCount") or 0 for v in vids]
    top = max(vids, key=lambda v: v.get("viewCount") or 0)
    summary.append(
        {
            "channel": name,
            "subscribers": vids[0].get("numberOfSubscribers"),
            "videos_30d": len(vids),
            "avg_views": round(sum(views) / len(views)) if views else 0,
            "top_video": top["title"],
            "top_video_views": top.get("viewCount"),
            "top_video_url": top["url"],
        }
    )
summary.sort(key=lambda r: r["avg_views"], reverse=True)
for r in summary:
    print(f'{r["channel"]}: {r["videos_30d"]} videos, avg {r["avg_views"]:,} views, top: {r["top_video"]}')
save_csv(
    "competitors.csv",
    summary,
    ["channel", "subscribers", "videos_30d", "avg_views", "top_video", "top_video_views", "top_video_url"],
)
