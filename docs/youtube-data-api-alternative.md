# YouTube Data API quota too small? An alternative for public data

The official YouTube Data API is the right tool for your own channel and for anything that needs a login. For reading **public** video data, transcripts and comments at scale, its quota gets in the way. These Actors are an alternative for that job.

## The quota problem

- A Google Cloud project gets **10,000 quota units a day** by default, and **one search uses 100 of them**. That is about 100 searches a day.
- Captions (subtitles) through the official API are given only to the owner of the video.
- You need a Google Cloud project and an API key before you start.

Source for these numbers: the Actors' own READMEs, which compare them with the official API ([YouTube Scraper](https://apify.com/codespace/youtube-scraper?utm_source=github&utm_medium=docs&utm_campaign=youtube-scraper-examples&utm_content=api-alternative)). Check Google's current documentation for your project's quota.

## What changes with the Actors

| | Official YouTube Data API | These Actors |
|---|---|---|
| Setup | Google Cloud project, API key | Apify account and token (free plan to start) |
| Limit | 10,000 units per day, search = 100 units | No daily quota. You pay per result |
| Subtitles of any public video | Only for videos you own | Yes, in the video price (YouTube Scraper) or as a transcript (Transcript Scraper) |
| Comments | Counted in quota | $1.50 per 1,000 (Starter plan), no quota |
| Login-only data (private videos, your analytics) | Yes, with OAuth | No. The Actors never log in |
| Cost | Free inside the quota | Pay per result, blocked rows are free |

Use both when it makes sense: the Transcript Scraper can even add exact counts from the official API if you give it your own free key.

## Try it with the same video in both worlds

```bash
python python/01_video_details.py https://youtu.be/aircAruvnKk
```

## Migrating from another YouTube scraper

The three Actors use the same input and output field names as the most-used YouTube scraper on the Apify Store (`startUrls`, `searchQueries`, `maxResults`, `title`, `viewCount`, `likes`, `channelName`, `numberOfSubscribers`). Existing spreadsheets, Make and Zapier scenarios and code usually keep working. Test with a small run first, and compare a few rows.

Start free: [YouTube Scraper](https://apify.com/codespace/youtube-scraper?utm_source=github&utm_medium=docs&utm_campaign=youtube-scraper-examples&utm_content=api-alternative-cta) · [Transcript Scraper](https://apify.com/codespace/youtube-transcript-scraper?utm_source=github&utm_medium=docs&utm_campaign=youtube-scraper-examples&utm_content=api-alternative-cta) · [Comments Scraper](https://apify.com/codespace/youtube-comments-scraper?utm_source=github&utm_medium=docs&utm_campaign=youtube-scraper-examples&utm_content=api-alternative-cta)

*Not affiliated with YouTube or Google. Check YouTube's terms and the laws that apply to you before collecting data.*
