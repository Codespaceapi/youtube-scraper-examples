"""Get the details of one or more YouTube videos (views, likes, comments, channel).

Usage:  python 01_video_details.py https://youtu.be/aircAruvnKk [more links or IDs]
Cost:   about $0.003 per video on the Apify Starter plan (see the Pricing tab).
"""
import sys

from common import VIDEOS, report, run_actor, save_json, split_rows

links = sys.argv[1:] or ["https://www.youtube.com/watch?v=aircAruvnKk"]

rows = run_actor(
    VIDEOS,
    {"startUrls": [{"url": u} for u in links], "maxResults": len(links)},
    max_cost_usd=1,  # safety limit for this run
)
report(rows)
good, _, _ = split_rows(rows)
for v in good:
    print(f'{v["title"]}\n  views={v["viewCount"]:,} likes={v.get("likes")} comments={v.get("commentsCount")} channel={v["channelName"]}')
save_json("video_details.json", rows)
