#!/usr/bin/env bash
# Live HTTP APIs with curl. Set your token first:  export APIFY_TOKEN=...
set -euo pipefail
: "${APIFY_TOKEN:?Set APIFY_TOKEN first (https://console.apify.com/settings/integrations)}"

echo "== Transcript as JSON =="
curl -s -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://codespace--youtube-transcript-scraper.apify.actor/?url=https://youtu.be/8jPQjjsBbIc&languages=en" | head -c 600; echo

echo "== Subtitle file (srt) =="
curl -s -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://codespace--youtube-transcript-scraper.apify.actor/?url=8jPQjjsBbIc&format=srt" | head -n 12

echo "== Video details =="
curl -s -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://codespace--youtube-scraper.apify.actor/?url=https://youtu.be/aircAruvnKk" | head -c 600; echo

echo "== Search with filters =="
curl -s -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://codespace--youtube-scraper.apify.actor/search?q=espresso+tutorial&maxResults=5&dateFilter=week" | head -c 600; echo

echo "== 100 comments =="
curl -s -H "Authorization: Bearer $APIFY_TOKEN" \
  "https://codespace--youtube-comments-scraper.apify.actor/?url=https://youtu.be/aircAruvnKk&maxComments=100" | head -c 600; echo
