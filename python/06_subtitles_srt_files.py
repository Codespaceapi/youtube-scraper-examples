"""Download SRT subtitle files for a list of videos (for editing or translating).

Usage:  python 06_subtitles_srt_files.py https://youtu.be/8jPQjjsBbIc [more links]
Output: output/subtitles/<videoId>.srt
"""
import re
import sys

from common import OUTPUT_DIR, TRANSCRIPTS, report, run_actor, split_rows

links = sys.argv[1:] or ["https://www.youtube.com/watch?v=8jPQjjsBbIc"]

rows = run_actor(
    TRANSCRIPTS,
    {"urls": links, "includeSrt": True, "languages": ["en"]},
    max_cost_usd=1,
)
report(rows)
good, _, _ = split_rows(rows)

folder = OUTPUT_DIR / "subtitles"
folder.mkdir(parents=True, exist_ok=True)
for row in good:
    if not row.get("srt"):
        continue
    name = re.sub(r"[^A-Za-z0-9_-]", "_", row["videoId"])
    (folder / f"{name}.srt").write_text(row["srt"], encoding="utf-8")
    print("Saved", folder / f"{name}.srt")
