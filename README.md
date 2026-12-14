# YouTube Scraper API Examples: Python, Node.js and curl

Working examples for getting **YouTube video data, transcripts, subtitles and comments** as clean JSON or CSV. No Google Cloud project, no YouTube API key, no daily quota. Built on three Apify Actors.

[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![Node](https://img.shields.io/badge/node-18%2B-blue)

> **Need it hosted?** The scraping runs on Apify, so there is nothing to install and no proxy to buy. YouTube sometimes blocks requests; blocked videos are free and can be run again later. Start free: [YouTube Scraper](https://apify.com/codespace/youtube-scraper?utm_source=github&utm_medium=readme&utm_campaign=youtube-scraper-examples&utm_content=top) · [Transcript Scraper](https://apify.com/codespace/youtube-transcript-scraper?utm_source=github&utm_medium=readme&utm_campaign=youtube-scraper-examples&utm_content=top) · [Comments Scraper](https://apify.com/codespace/youtube-comments-scraper?utm_source=github&utm_medium=readme&utm_campaign=youtube-scraper-examples&utm_content=top)
> Pay per result, from $2.50 per 1,000 transcripts and $1.50 per 1,000 comments (Starter plan). Apify's free plan includes monthly credit to try all examples.
> *I'm Finn. I maintain these Actors and this repo. The links above are to our own product.*

## Quick start

```bash
git clone https://github.com/Codespaceapi/youtube-scraper-examples.git
cd youtube-scraper-examples
pip install -r requirements.txt
cp .env.example .env        # then paste your Apify token into .env
python python/04_transcript_single.py https://youtu.be/8jPQjjsBbIc
```

Get your token at https://console.apify.com/settings/integrations (free account). Windows PowerShell: use `copy .env.example .env`.

## What can you do with it?

| I want to... | Run this |
|---|---|
| Get the details of a video (views, likes, channel) | `python/01_video_details.py` |
| List the newest videos of a channel as CSV | `python/02_channel_latest_videos.py` |
| Find what is popular on a topic this week | `python/03_search_topic.py` |
| Get a transcript with timestamps | `python/04_transcript_single.py` |
| Turn a channel into LLM or RAG chunks | `python/05_channel_transcripts_for_llm.py` |
| Download SRT subtitle files | `python/06_subtitles_srt_files.py` |
| Export top comments to CSV | `python/07_comments_top.py` |
| Collect only new comments every day | `python/08_comments_daily_new.py` |
| Compare competitor channels | `python/09_competitor_report.py` |
| Follow a channel and get transcripts of new uploads | `python/10_channel_monitor.py` |
| Get the comments of a whole channel | `python/11_whole_channel_comments.py` |
| Retry the videos YouTube blocked | `python/12_retry_blocked.py` |
| Call one HTTP request from an app or agent | `python/13_live_api.py`, `curl/live-api.sh` |
| Make a weekly Markdown report of a channel | `python/14_weekly_channel_report.py` |
| Know the bill before you run | `python/cost_estimator.py` |

Node.js: `node/01_video_details.mjs`, `node/02_transcript.mjs`, `node/03_comments.mjs`, `node/04_live_api.mjs` (`npm install` first).

More situations (Shorts, playlists, speech-to-text, translation, AI summaries, no-code tools) are in **[docs/use-cases.md](docs/use-cases.md)**.

## Example: a transcript in 6 lines

```python
from apify_client import ApifyClient

client = ApifyClient("YOUR_APIFY_TOKEN")
run = client.actor("codespace/youtube-transcript-scraper").call(
    run_input={"urls": ["https://www.youtube.com/watch?v=8jPQjjsBbIc"], "languages": ["en"]}
)
```

The examples in this repo wrap this in `python/common.py`, which also works with both `apify-client` 2.x (runs are dicts) and 3.x (runs are objects), and sets a spending limit on every run. Sample output rows are in [`sample-output/`](sample-output/).

## Use it from an AI agent

The Apify MCP server lets Claude, Cursor and VS Code call these Actors as tools. Setup in [docs/mcp-and-agents.md](docs/mcp-and-agents.md). Ready-made skills for agents: [youtube-data-skills](https://github.com/Codespaceapi/youtube-data-skills).

## Why a hosted Actor instead of your own scraper?

| | |
|---|---|
| **Pay per result** | $2.50 per 1,000 transcripts, $1.50 per 1,000 comments, $3 per 1,000 videos (Starter plan). Blocked rows are free. |
| **Nothing to maintain** | Proxies, retries and YouTube changes are handled for you. If something breaks, open an issue on the Actor page. |
| **One request, one answer** | A live HTTP API for apps and AI agents, no run to start and wait for. |
| **Easy to switch** | Same field names as the most-used YouTube scraper on the Apify Store. |
| **No YouTube API quota** | No Google Cloud project. See [docs/youtube-data-api-alternative.md](docs/youtube-data-api-alternative.md). |

Prefer to run your own scraper? That is fine too: the parsing code in these examples (CSV export, chunking, daily-new logic) works with any source of the same rows.

## Docs

- [Use cases: which Actor, which example](docs/use-cases.md)
- [Errors and edge cases](docs/errors-and-edge-cases.md) (blocked videos are free and can be retried)
- [YouTube Data API alternative](docs/youtube-data-api-alternative.md)
- [Costs](docs/costs.md)
- [MCP and AI agents](docs/mcp-and-agents.md)
- [No-code: Google Sheets, Make, n8n, Zapier](docs/no-code-integrations.md)

## Tests

```bash
python -m unittest discover -s tests
```

The tests use a fake client and cost nothing. The example scripts call the live Actors and cost a few cents; each one sets a spending limit. The Node.js examples are plain wrappers of the same calls.

## When something stops working

YouTube changes often. If an example or an Actor starts failing, open an issue here (examples) or on the Actor's **Issues** tab on Apify (data problems). Blocked rows have `retryable: true` and cost nothing, see [docs/errors-and-edge-cases.md](docs/errors-and-edge-cases.md).

## Legal and responsible use

Not affiliated with, endorsed by or sponsored by YouTube or Google. YouTube is a trademark of Google LLC. You are responsible for lawful use and for following YouTube's terms and the laws that apply to you, including data protection rules such as the GDPR. The Actors read publicly visible data, never log in, do not bypass access controls and do not download videos. Transcripts and comments belong to their creators: do not republish them as your own work.

## Contributing

Issues and pull requests are welcome, see [CONTRIBUTING.md](CONTRIBUTING.md). Found a bug in an Actor itself? Use the **Issues** tab on its Apify page.

## License

MIT, see [LICENSE](LICENSE).
