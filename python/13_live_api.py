"""Use the live HTTP APIs: one request, one answer. No run to start or wait for.

Good for apps and AI agents that need one transcript, one video or a few comments
right now. Channels and playlists need a normal run (see the other examples).

Usage:  python 13_live_api.py
Note:   the live API server runs in your own Apify account, so Apify also bills you
        for the time the server is running (see the Actor pages).
"""
import os

import requests

from common import _load_dotenv

_load_dotenv()
HEADERS = {"Authorization": f"Bearer {os.environ['APIFY_TOKEN']}"}

# 1. One transcript
r = requests.get(
    "https://codespace--youtube-transcript-scraper.apify.actor/",
    params={"url": "https://youtu.be/8jPQjjsBbIc", "languages": "en"},
    headers=HEADERS,
    timeout=120,
)
print("transcript:", r.status_code, str(r.json())[:200])

# 2. Subtitle file only (srt)
r = requests.get(
    "https://codespace--youtube-transcript-scraper.apify.actor/",
    params={"url": "8jPQjjsBbIc", "format": "srt"},
    headers=HEADERS,
    timeout=120,
)
print("srt:", r.status_code, r.text[:120].replace("\n", " | "))

# 3. Video details
r = requests.get(
    "https://codespace--youtube-scraper.apify.actor/",
    params={"url": "https://youtu.be/aircAruvnKk"},
    headers=HEADERS,
    timeout=120,
)
print("video:", r.status_code, str(r.json())[:200])

# 4. A search with filters
r = requests.get(
    "https://codespace--youtube-scraper.apify.actor/search",
    params={"q": "espresso tutorial", "maxResults": 5, "dateFilter": "week"},
    headers=HEADERS,
    timeout=120,
)
print("search:", r.status_code, str(r.json())[:200])

# 5. 100 comments
r = requests.get(
    "https://codespace--youtube-comments-scraper.apify.actor/",
    params={"url": "https://youtu.be/aircAruvnKk", "maxComments": 100},
    headers=HEADERS,
    timeout=120,
)
print("comments:", r.status_code, str(r.json())[:200])
