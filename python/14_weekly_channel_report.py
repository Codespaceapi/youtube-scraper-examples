"""Make a Markdown report of a channel's last 7 days: top videos and new comments.

Usage:  python 14_weekly_channel_report.py https://www.youtube.com/@3blue1brown
Output: output/weekly_report.md

Step 1 lists the videos of the last 7 days (YouTube Scraper).
Step 2 counts the comments written in the last 7 days on those videos (YouTube Comments Scraper).
"""
import sys
from decimal import Decimal

from common import COMMENTS, VIDEOS, _get, get_client, OUTPUT_DIR, report, split_rows


def build_report(channel: str, videos: list[dict], comments: list[dict]) -> str:
    """Turn video rows and comment rows into a short Markdown report. No network."""
    per_video: dict[str, int] = {}
    for c in comments:
        vid = c.get("videoId")
        if vid:
            per_video[vid] = per_video.get(vid, 0) + 1
    top = sorted(videos, key=lambda v: v.get("viewCount") or 0, reverse=True)[:5]
    total_views = sum(v.get("viewCount") or 0 for v in videos)
    lines = [
        f"# Weekly report: {channel}",
        "",
        f"- Videos in the last 7 days: **{len(videos)}**",
        f"- Views on those videos: **{total_views:,}**",
        f"- New comments in the last 7 days: **{len(comments)}**",
        "",
        "## Top videos",
        "",
    ]
    if not top:
        lines.append("No videos in the last 7 days.")
    else:
        lines += ["| Title | Views | Likes | New comments |", "|---|---:|---:|---:|"]
        for v in top:
            title = (v.get("title") or "?").replace("|", "/")
            lines.append(
                f"| [{title}]({v.get('url')}) | {(v.get('viewCount') or 0):,} "
                f"| {(v.get('likes') or 0):,} | {per_video.get(v.get('id') or v.get('videoId'), 0)} |"
            )
    lines.append("")
    return "\n".join(lines)


def main() -> None:
    channel = sys.argv[1] if len(sys.argv) > 1 else "https://www.youtube.com/@3blue1brown"
    client = get_client()
    listing = client.actor(VIDEOS).call(
        run_input={"startUrls": [{"url": channel}], "maxResults": 30, "oldestPostDate": "7 days"},
        max_total_charge_usd=Decimal("2"),
    )
    dataset_id = _get(listing, "default_dataset_id", "defaultDatasetId")
    videos, _, _ = split_rows(client.dataset(dataset_id).iterate_items())
    comments: list[dict] = []
    if videos:
        run = client.actor(COMMENTS).call(
            run_input={"datasetId": dataset_id, "maxComments": 100, "oldestCommentDate": "7 days", "includeReplies": False},
            max_total_charge_usd=Decimal("3"),
        )
        rows = list(client.dataset(_get(run, "default_dataset_id", "defaultDatasetId")).iterate_items())
        report(rows)
        comments, _, _ = split_rows(rows)
    OUTPUT_DIR.mkdir(exist_ok=True)
    path = OUTPUT_DIR / "weekly_report.md"
    path.write_text(build_report(channel, videos, comments), encoding="utf-8")
    print(f"Saved {path}")


if __name__ == "__main__":
    main()
