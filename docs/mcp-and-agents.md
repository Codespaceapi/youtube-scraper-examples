# Use the Actors from AI agents (MCP)

The Apify MCP server lets Claude, Cursor, VS Code and other MCP clients call Actors as tools. Load only the three YouTube Actors so the agent has a short, clear tool list.

Server URL:

```
https://mcp.apify.com?tools=codespace/youtube-scraper,codespace/youtube-transcript-scraper,codespace/youtube-comments-scraper
```

On the first connection your browser opens so you can sign in to Apify and approve access. Official setup guide: https://docs.apify.com/platform/integrations/mcp

## Claude Code

```bash
claude mcp add --transport http apify "https://mcp.apify.com?tools=codespace/youtube-scraper,codespace/youtube-transcript-scraper,codespace/youtube-comments-scraper"
```

## Other clients (Cursor, VS Code, Claude Desktop)

Add a remote server with the URL above, or use the Apify configurator at https://mcp.apify.com. If your client does not support remote servers, the Apify docs describe a local server you can run instead.

## Ready-made agent skills

The sister repository `youtube-data-skills` has skills that tell an agent how to use these Actors for channel research, transcript summaries, comment mining and more.
