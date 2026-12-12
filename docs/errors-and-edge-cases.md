# Errors and edge cases

Every video you ask for gets a row. Rows that could not give you data say why, so nothing disappears quietly. Examples: `python/common.py` has `split_rows()` that sorts rows into good, retryable and error rows.

## Transcript Scraper: the `status` field

| Status | Meaning | What to do |
|---|---|---|
| `ok` | Transcript delivered | Use `text`, `segments`, `chunks` |
| `no_captions` | The creator turned captions off | Switch on `aiFallback` (speech-to-text, paid Apify plan) |
| `no_transcript_in_language` | None of your languages exist and the fallback is off | Add languages or keep `anyLanguageFallback: true` |
| `video_unavailable` | Private, deleted or region-blocked | Nothing to do. Try `proxyCountry` for region-locked videos |
| `age_restricted` | YouTube needs a login | Not possible. The Actor never logs in |
| `translation_failed` | YouTube refused the machine translation | Put the wanted language first in `languages` |
| `blocked_or_network` | Still blocked after all retries. **Free.** `retryable: true` | Run again later (`python/12_retry_blocked.py`) |
| `languages_listed`, `listed` | You used a list-only mode | Expected |

Each row is charged as one video, except `blocked_or_network`, which is free. Turn off `includeFailedVideos` if you do not want rows (or charges) for videos without a transcript.

## Comments Scraper: the `error` field

`COMMENTS_TURNED_OFF`, `NO_COMMENTS`, `VIDEO_UNAVAILABLE`, `DATE_FILTER_TOO_STRICT`, `INVALID_INPUT` (for example a channel link instead of a video link). These rows are free. `retryable: true` rows were blocked and are free too.

## YouTube Scraper: the `error` field

`VIDEO_UNAVAILABLE`, `AGE_RESTRICTED`, `CHANNEL_DOES_NOT_EXIST`, `NO_RESULTS`, `DATE_FILTER_TOO_STRICT`, `INVALID_INPUT`. Age-restricted videos still return their public details, but no subtitles, AI or comments.

## Things that surprise people

- **Dates are approximate** in fast mode and for old comments. YouTube only shows "3 weeks ago".
- **Daily comment runs:** look back a little longer than a day and remove duplicates by `cid` (`python/08_comments_daily_new.py` does this). A pinned comment older than the cut-off is left out.
- **Rounded counts:** YouTube rounds some numbers ("79K"). The Transcript Scraper can add exact counts if you provide your own YouTube Data API key.
- **Live API limits:** the live API takes video links only (up to 10 videos for transcripts and video details, 5 for comments). Channels, playlists and searches through the transcript Actor need a normal run.
- **The live API server runs in your own Apify account**, so Apify also bills you for server time on top of the per-result prices.
- **Cost limits:** pass `max_cost_usd` (Python) or `maxCostUsd` (Node) so a run stops cleanly before it goes over.
- **No YouTube API key and no proxy needed.** Residential proxies are included in the Actors' prices. Leave the proxy setting on its default.

## What these Actors cannot do

Private and members-only videos, live chat messages, deleted comments, downloading video files, and exact comment times.
