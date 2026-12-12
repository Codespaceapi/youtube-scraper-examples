# n8n: get YouTube transcripts

`transcripts-workflow.json` has three nodes: Start → HTTP Request (runs the Transcript Scraper and waits for the result) → Filter (keeps rows with `status = ok`).

1. In n8n: **Workflows → Import from file** and pick `transcripts-workflow.json`.
2. Create a credential **Header Auth**: name `Authorization`, value `Bearer <your Apify token>`. Select it in the *Get transcripts* node.
3. Change the video link in the body, then **Execute workflow**.

Notes
- `maxTotalChargeUsd=1` is the spending limit for the run. Keep it.
- For channels, put the channel link in `urls` and add `"maxVideosPerSource": 10`.
- Add a Schedule Trigger instead of Start for a daily or weekly run.
- Prefer a ready-made node? n8n also has an Apify node: https://docs.apify.com/platform/integrations/n8n
- This file was written from n8n's documented node format. If a node shows a version warning on import, just re-select the node type.
