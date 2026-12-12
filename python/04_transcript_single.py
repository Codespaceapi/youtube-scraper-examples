"""Get the transcript of one video: plain text plus timed segments.

Usage:  python 04_transcript_single.py https://youtu.be/8jPQjjsBbIc [language]
Cost:   about $0.0025 per video on the Apify Starter plan.
Status: every row has a "status". "ok" means you got a transcript. Other values
        (no_captions, video_unavailable, age_restricted, ...) are explained in
        docs/errors-and-edge-cases.md.
"""
import sys

from common import TRANSCRIPTS, run_actor, save_json

url = sys.argv[1] if len(sys.argv) > 1 else "https://www.youtube.com/watch?v=8jPQjjsBbIc"
language = sys.argv[2] if len(sys.argv) > 2 else "en"

rows = run_actor(TRANSCRIPTS, {"urls": [url], "languages": [language]}, max_cost_usd=0.5)
row = rows[0]
print("status:", row.get("status"), "| language:", row.get("transcriptLanguageCode"))
if row.get("status") == "ok":
    print(f'{row["title"]} ({row["wordCount"]} words)')
    for seg in row["segments"][:5]:
        print(f'  [{seg["start"]:7.2f}s] {seg["text"]}')
    save_json("transcript.json", row)
else:
    print("No transcript. Reason:", row.get("status"), row.get("note", ""))
