"""Find the most viewed videos about a topic from the last week and save them as CSV.

Usage:  python 03_search_topic.py "espresso tutorial"
Change dateFilter (hour, today, week, month, year), sortingOrder (relevance, rating,
date, views) and lengthFilter (under4, between420, plus20) to fit your question.
"""
import sys

from common import VIDEOS, report, run_actor, save_csv, split_rows

query = " ".join(sys.argv[1:]) or "espresso tutorial"

rows = run_actor(
    VIDEOS,
    {
        "searchQueries": [query],
        "maxResults": 25,
        "dateFilter": "week",
        "sortingOrder": "views",
    },
    max_cost_usd=2,
)
report(rows)
good, _, _ = split_rows(rows)
save_csv(
    "search_results.csv",
    good,
    ["title", "url", "viewCount", "date", "channelName", "numberOfSubscribers", "durationSeconds"],
)
