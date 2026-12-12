"""Estimate what a job costs BEFORE you run it. Prices are Apify Starter plan prices.

Check the Pricing tab of each Actor for the price of your own plan; prices can change.

Usage:  python cost_estimator.py --videos 1000 --transcripts 1000 --comments 5000
        python cost_estimator.py --videos 100 --ai-minutes 1000
"""
import argparse

# USD per unit, Starter plan (from the Actor pages, December 2026)
PRICES = {
    "video": 0.003,
    "video_fast": 0.001,
    "transcript": 0.0025,
    "comment": 0.0015,  # comments Actor; the video Actor charges the same per comment
    "ai_minute": 0.005,  # AI summary or AI description, per video minute
    "speech_minute": 0.007,
}

p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
p.add_argument("--videos", type=int, default=0, help="video rows (YouTube Scraper)")
p.add_argument("--fast", action="store_true", help="price videos at the fast-mode rate")
p.add_argument("--transcripts", type=int, default=0, help="transcripts (Transcript Scraper)")
p.add_argument("--comments", type=int, default=0, help="comments incl. replies")
p.add_argument("--ai-minutes", type=int, default=0, help="video minutes that get an AI summary")
p.add_argument("--speech-minutes", type=int, default=0, help="audio minutes of speech-to-text")
a = p.parse_args()

lines = [
    ("videos", a.videos * (PRICES["video_fast"] if a.fast else PRICES["video"])),
    ("transcripts", a.transcripts * PRICES["transcript"]),
    ("comments", a.comments * PRICES["comment"]),
    ("AI summary minutes", a.ai_minutes * PRICES["ai_minute"]),
    ("speech-to-text minutes", a.speech_minutes * PRICES["speech_minute"]),
]
total = 0.0
for name, cost in lines:
    if cost:
        print(f"{name:<24} ${cost:>9.2f}")
        total += cost
print(f"{'TOTAL (Starter plan)':<24} ${total:>9.2f}")
print("Blocked rows are free, so the real bill is usually a bit lower.")
print("Try it free (Apify's free plan has monthly credit): https://apify.com/codespace?utm_source=github&utm_medium=cli&utm_campaign=youtube-scraper-examples&utm_content=cost-estimator")
