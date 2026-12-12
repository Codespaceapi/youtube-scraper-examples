"""Follow a channel: get transcripts of NEW uploads only. Run it on a schedule.

skipPreviouslyScraped makes the Actor remember what it already delivered, so each
run only picks up new videos and you only pay for those.

Usage:  python 10_channel_monitor.py https://www.youtube.com/@TED
Tip:    run it daily with cron, Windows Task Scheduler, or an Apify schedule.
"""
import sys

from common import TRANSCRIPTS, report, run_actor, save_json, split_rows

channel = sys.argv[1] if len(sys.argv) > 1 else "https://www.youtube.com/@TED"

rows = run_actor(
    TRANSCRIPTS,
    {"urls": [channel], "maxVideosPerSource": 10, "skipPreviouslyScraped": True, "languages": ["en"]},
    max_cost_usd=2,
)
report(rows)
good, _, _ = split_rows(rows)
if good:
    for v in good:
        print("NEW:", v["title"], v["url"])
    save_json("new_uploads.json", good)
else:
    print("No new videos with a transcript since the last run.")
