# No code: Google Sheets, Make, n8n, Zapier

You do not need to write code to use the Actors. Apify connects to the most common tools.

| Tool | How | Where to start |
|---|---|---|
| **Google Sheets** | Apify's Google Sheets integration writes the results of a run into a sheet | Actor page → *Integrations* tab |
| **Make** | Use the Apify module "Run an Actor" or "Run a task", then read the dataset | https://docs.apify.com/platform/integrations/make |
| **n8n** | Use the Apify node, or an HTTP Request node with the run-sync URL from `curl/run-sync.sh` | https://docs.apify.com/platform/integrations/n8n |
| **Zapier** | Apify app: "Run Actor", then "Get dataset items" | https://docs.apify.com/platform/integrations/zapier |
| **Slack, email, any webhook** | Apify webhooks call your URL when a run finishes | Actor page → *Integrations* tab |

## A simple daily workflow (any tool)

1. Create a **Task** on the Actor page with your input, for example the channel link and `skipPreviouslyScraped: true`.
2. Add a **Schedule** (daily).
3. Add an **Integration**: send the new rows to Google Sheets, or to Slack.

The input fields for each situation are in [use-cases.md](use-cases.md).
