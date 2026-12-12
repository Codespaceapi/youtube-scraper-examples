"""Collect only NEW comments since the last run (run it once a day).

Reads newest first and stops at the cut-off date. To never miss a comment, the
look-back is a bit longer than a day, and duplicates are removed by comment ID (cid).

Usage:  python 08_comments_daily_new.py https://youtu.be/aircAruvnKk [more links]
State:  output/seen_cids.json (comment IDs already stored)
"""
import json
import sys

from common import COMMENTS, OUTPUT_DIR, report, run_actor, save_csv, split_rows

links = sys.argv[1:] or ["https://youtu.be/aircAruvnKk"]
state_file = OUTPUT_DIR / "seen_cids.json"
seen: set[str] = set(json.loads(state_file.read_text())) if state_file.exists() else set()

rows = run_actor(
    COMMENTS,
    {
        "startUrls": [{"url": u} for u in links],
        "maxComments": 10000,
        "oldestCommentDate": "2 days",  # a bit more than 1 day on purpose
        "includeReplies": False,
    },
    max_cost_usd=5,
)
report(rows)
good, _, _ = split_rows(rows)
new = [r for r in good if r.get("cid") not in seen]
print(f"{len(new)} new comments ({len(good) - len(new)} already seen)")

if new:
    save_csv("new_comments.csv", new, ["publishedAt", "videoId", "author", "comment", "voteCount", "cid"])
OUTPUT_DIR.mkdir(exist_ok=True)
state_file.write_text(json.dumps(sorted(seen | {r["cid"] for r in good if r.get("cid")})))
