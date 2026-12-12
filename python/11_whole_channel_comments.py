"""Export the comments of a WHOLE channel in two steps.

1. YouTube Scraper lists the channel's videos (fast mode is enough).
2. YouTube Comments Scraper reads the comments of every video from that dataset.

Usage:  python 11_whole_channel_comments.py https://www.youtube.com/@3blue1brown 10 50
        (channel, number of videos, comments per video)
"""
import sys
from decimal import Decimal

from common import COMMENTS, VIDEOS, _get, get_client, report, save_csv, split_rows

channel = sys.argv[1] if len(sys.argv) > 1 else "https://www.youtube.com/@3blue1brown"
n_videos = int(sys.argv[2]) if len(sys.argv) > 2 else 5
per_video = int(sys.argv[3]) if len(sys.argv) > 3 else 50

client = get_client()
listing = client.actor(VIDEOS).call(
    run_input={"startUrls": [{"url": channel}], "maxResults": n_videos, "fastMode": True},
    max_total_charge_usd=Decimal("1"),
)
dataset_id = _get(listing, "default_dataset_id", "defaultDatasetId")

run = client.actor(COMMENTS).call(
    run_input={"datasetId": dataset_id, "maxComments": per_video, "sortCommentsBy": "TOP_COMMENTS", "includeReplies": False},
    max_total_charge_usd=Decimal(str(max(2, n_videos * per_video * 0.003))),
)
rows = list(client.dataset(_get(run, "default_dataset_id", "defaultDatasetId")).iterate_items())
report(rows)
good, _, _ = split_rows(rows)
save_csv("channel_comments.csv", good, ["title", "videoId", "author", "comment", "voteCount", "publishedAt"])
