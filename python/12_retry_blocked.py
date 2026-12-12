"""Run again the videos that YouTube blocked (those rows are free).

Rows marked "retryable": true were blocked after all retries. Running them again
later usually works. This script reads a saved transcript run and retries only those.

Usage:  python 12_retry_blocked.py output/transcripts_run1.json
        (a JSON list of rows, for example saved with common.save_json)
"""
import json
import sys

from common import TRANSCRIPTS, report, run_actor, save_json, split_rows

if len(sys.argv) < 2:
    sys.exit(__doc__)
rows = json.loads(open(sys.argv[1], encoding="utf-8").read())
_, retry, _ = split_rows(rows)
urls = [r.get("url") or r.get("videoId") for r in retry]
print(f"{len(urls)} blocked videos to retry")
if urls:
    again = run_actor(TRANSCRIPTS, {"urls": urls}, max_cost_usd=2)
    report(again)
    save_json("transcripts_retry.json", again)
