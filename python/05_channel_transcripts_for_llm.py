"""Turn the last 30 days of a channel into LLM-ready chunks (one JSON line per chunk).

Good for RAG, "chat with this channel" tools and summaries. The Actor splits the
transcript for you when chunkSize is set (about this many characters per chunk).

Usage:  python 05_channel_transcripts_for_llm.py https://www.youtube.com/@TED
Output: output/chunks.jsonl
"""
import json
import sys

from common import OUTPUT_DIR, TRANSCRIPTS, report, run_actor, split_rows

channel = sys.argv[1] if len(sys.argv) > 1 else "https://www.youtube.com/@TED"

rows = run_actor(
    TRANSCRIPTS,
    {
        "urls": [channel],
        "maxVideosPerSource": 20,
        "publishedAfter": "30 days",
        "languages": ["en"],
        "chunkSize": 1500,
        "includeVideoDetails": True,
    },
    max_cost_usd=3,
)
report(rows)
good, _, _ = split_rows(rows)

OUTPUT_DIR.mkdir(exist_ok=True)
count = 0
with (OUTPUT_DIR / "chunks.jsonl").open("w", encoding="utf-8") as f:
    for row in good:
        for chunk in row.get("chunks") or []:
            record = {
                "videoId": row["videoId"],
                "url": row["url"],
                "title": row["title"],
                "channel": row.get("channelName"),
                "published": row.get("publishDate"),
                "chunk": chunk,
            }
            f.write(json.dumps(record, ensure_ascii=False) + "\n")
            count += 1
print(f"Wrote {count} chunks from {len(good)} videos to output/chunks.jsonl")
