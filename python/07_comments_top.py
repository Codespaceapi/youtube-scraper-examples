"""Export the top comments of a video (with replies) to CSV.

Usage:  python 07_comments_top.py https://www.youtube.com/watch?v=aircAruvnKk 500
Cost:   about $0.0015 per comment on the Apify Starter plan. The cost limit below
        protects you from a surprise bill on a video with huge comment threads.
"""
import sys

from common import COMMENTS, report, run_actor, save_csv, split_rows

url = sys.argv[1] if len(sys.argv) > 1 else "https://www.youtube.com/watch?v=aircAruvnKk"
limit = int(sys.argv[2]) if len(sys.argv) > 2 else 200

rows = run_actor(
    COMMENTS,
    {
        "startUrls": [{"url": url}],
        "maxComments": limit,
        "sortCommentsBy": "TOP_COMMENTS",
        "includeReplies": True,
        "maxRepliesPerComment": 10,
    },
    max_cost_usd=max(1.0, limit * 0.003),
)
report(rows)
good, _, _ = split_rows(rows)
save_csv(
    "comments.csv",
    good,
    ["type", "replyToCid", "cid", "author", "comment", "voteCount", "replyCount", "hasCreatorHeart", "isPinned", "publishedAt"],
)
