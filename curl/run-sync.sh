#!/usr/bin/env bash
# Run an Actor and get the results in ONE request (no polling). Works for channels too.
# Set your token first:  export APIFY_TOKEN=...
set -euo pipefail
: "${APIFY_TOKEN:?Set APIFY_TOKEN first}"

curl -s -X POST \
  -H "Authorization: Bearer $APIFY_TOKEN" -H "Content-Type: application/json" \
  -d '{"startUrls":[{"url":"https://www.youtube.com/@3blue1brown"}],"maxResults":5,"fastMode":true}' \
  "https://api.apify.com/v2/acts/codespace~youtube-scraper/run-sync-get-dataset-items?maxTotalChargeUsd=1"
