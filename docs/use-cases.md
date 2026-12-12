# Use cases: which Actor, which example, which settings

Find your situation, then open the example. All prices are Apify Starter plan prices from the Actor pages (December 2026). Check the **Pricing** tab for your own plan.

| # | Your situation | Actor | Example | Key settings |
|---|---|---|---|---|
| 1 | Details of one video or Short | [YouTube Scraper](https://apify.com/codespace/youtube-scraper?utm_source=github&utm_medium=docs&utm_campaign=youtube-scraper-examples&utm_content=use-cases) | `python/01_video_details.py` | `startUrls` |
| 2 | Newest videos of a channel, as a spreadsheet | YouTube Scraper | `python/02_channel_latest_videos.py` | `maxResults`, `sortVideosBy` |
| 3 | A big channel, cheap listing (titles, views, dates) | YouTube Scraper | `python/02_channel_latest_videos.py --fast` | `fastMode: true` (about a third of the price; dates are approximate) |
| 4 | Only the videos from the last 7 or 30 days | YouTube Scraper | `python/09_competitor_report.py` | `oldestPostDate: "30 days"` |
| 5 | Compare competitors: posting rhythm, average views | YouTube Scraper | `python/09_competitor_report.py` | several `startUrls` |
| 6 | Research a topic: what is popular this week | YouTube Scraper | `python/03_search_topic.py` | `searchQueries`, `dateFilter`, `sortingOrder`, `lengthFilter` |
| 7 | Find creators in a niche (subscribers, views) | YouTube Scraper | `python/03_search_topic.py` | read `numberOfSubscribers`, `channelName` |
| 8 | Shorts of a channel | YouTube Scraper | edit example 02 | `maxResultsShorts` |
| 9 | Videos of a playlist | YouTube Scraper | edit example 02 | playlist link in `startUrls` |
| 10 | Transcript of one video | [Transcript Scraper](https://apify.com/codespace/youtube-transcript-scraper?utm_source=github&utm_medium=docs&utm_campaign=youtube-scraper-examples&utm_content=use-cases) | `python/04_transcript_single.py` | `urls`, `languages` |
| 11 | Transcripts of a whole channel for an LLM or RAG | Transcript Scraper | `python/05_channel_transcripts_for_llm.py` | `chunkSize`, `publishedAfter` |
| 12 | SRT or VTT subtitle files | Transcript Scraper | `python/06_subtitles_srt_files.py` | `includeSrt`, `includeVtt` |
| 13 | Videos with no captions | Transcript Scraper | edit example 04 | `aiFallback: true` (speech-to-text, paid Apify plan, $0.007 per audio minute) |
| 14 | A transcript in another language | Transcript Scraper | edit example 04 | `languages` first, then `translateTo` (YouTube limits machine translation, so it can fail) |
| 15 | Transcripts of new uploads only, on a schedule | Transcript Scraper | `python/10_channel_monitor.py` | `skipPreviouslyScraped: true` |
| 16 | Summary of a video | YouTube Scraper | edit example 01 | `aiVideoSummary: true` ($5 per 1,000 video minutes, paid Apify plan) |
| 17 | The top comments of a video | [Comments Scraper](https://apify.com/codespace/youtube-comments-scraper?utm_source=github&utm_medium=docs&utm_campaign=youtube-scraper-examples&utm_content=use-cases) | `python/07_comments_top.py` | `sortCommentsBy: TOP_COMMENTS` |
| 18 | Only new comments, every day | Comments Scraper | `python/08_comments_daily_new.py` | `oldestCommentDate` |
| 19 | Comments of a whole channel | YouTube Scraper + Comments Scraper | `python/11_whole_channel_comments.py` | `datasetId` |
| 20 | Pick a giveaway winner or find feature requests | Comments Scraper | `python/07_comments_top.py` | filter the CSV afterwards |
| 21 | One answer inside an app or an AI agent | all three | `python/13_live_api.py`, `curl/live-api.sh` | live API |
| 22 | An AI agent (Claude, Cursor, VS Code) uses the data | all three | [docs/mcp-and-agents.md](mcp-and-agents.md) | Apify MCP server |
| 23 | No code: Google Sheets, Make, n8n, Zapier | all three | [docs/no-code-integrations.md](no-code-integrations.md) | Apify integrations |
| 24 | Videos YouTube blocked in a run | all three | `python/12_retry_blocked.py` | free rows with `retryable: true` |
| 25 | Estimate the bill first | all three | `python/cost_estimator.py` | none |

Moving from another Apify YouTube scraper? The Actors use the same input and output field names as the most-used YouTube scraper on the Store (`startUrls`, `searchQueries`, `maxResults`, `title`, `viewCount`, `likes`, `channelName`, `numberOfSubscribers`), so existing workflows usually keep working. Test with a small run first.

Hit the quota of the official YouTube Data API? See [youtube-data-api-alternative.md](youtube-data-api-alternative.md).
