# What does it cost?

Prices below are Apify **Starter** plan prices from the Actor pages (December 2026). Other plans pay a bit more or less. The **Pricing** tab on each Actor shows your exact price. Prices can change.

| Actor | Unit | Price | Per 1,000 |
|---|---|---|---|
| [YouTube Scraper](https://apify.com/codespace/youtube-scraper?utm_source=github&utm_medium=docs&utm_campaign=youtube-scraper-examples&utm_content=costs) | video (subtitles included) | $0.003 | $3.00 |
| | video in fast mode | $0.001 | $1.00 |
| | comment added to a row | $0.0015 | $1.50 |
| | AI summary / AI description | $0.005 per video minute | $5.00 per 1,000 minutes |
| [Transcript Scraper](https://apify.com/codespace/youtube-transcript-scraper?utm_source=github&utm_medium=docs&utm_campaign=youtube-scraper-examples&utm_content=costs) | video | $0.0025 | $2.50 |
| | speech-to-text | $0.007 per audio minute | $7.00 per 1,000 minutes |
| [Comments Scraper](https://apify.com/codespace/youtube-comments-scraper?utm_source=github&utm_medium=docs&utm_campaign=youtube-scraper-examples&utm_content=costs) | comment or reply | $0.0015 | $1.50 |

Free: rows YouTube still blocks after all retries, videos with comments turned off, subtitles in the video price, channel details, and the proxy. The monthly credit of Apify's free plan is enough to test the examples.

Use `python/cost_estimator.py` before a big job:

```bash
python python/cost_estimator.py --videos 1000 --transcripts 1000 --comments 5000
```

Every example passes a spending limit, so a run stops cleanly before it goes over.
