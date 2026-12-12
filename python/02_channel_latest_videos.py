"""List the newest videos of a channel and save them as CSV.

Usage:  python 02_channel_latest_videos.py https://www.youtube.com/@3blue1brown 50
Tip:    add --fast for a cheaper listing (titles, views, approximate dates only).
"""
import sys

from common import VIDEOS, report, run_actor, save_csv, split_rows

args = [a for a in sys.argv[1:] if not a.startswith("--")]
fast = "--fast" in sys.argv
channel = args[0] if args else "https://www.youtube.com/@3blue1brown"
limit = int(args[1]) if len(args) > 1 else 20

rows = run_actor(
    VIDEOS,
    {"startUrls": [{"url": channel}], "maxResults": limit, "fastMode": fast},
    max_cost_usd=5,
)
report(rows)
good, _, _ = split_rows(rows)
save_csv(
    "channel_videos.csv",
    good,
    ["date", "title", "url", "viewCount", "likes", "commentsCount", "durationSeconds", "channelName"],
)
