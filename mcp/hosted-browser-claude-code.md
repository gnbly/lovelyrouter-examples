# Give Claude Code a hosted browser over MCP

Connect Claude Code (or Cursor / Codex) directly to a managed cloud browser at `https://lovelyrouter.com/mcp/browser` so your coding agent can inspect authenticated web apps, fill forms, take screenshots and reuse encrypted login profiles.

## 1. Add the browser MCP server (one command)

```bash
claude mcp add --transport http lovely-browser https://lovelyrouter.com/mcp/browser \
  --header "Authorization: Bearer $LOVELY_API_KEY"
```

Or add to `.mcp.json`:

```json
{
  "mcpServers": {
    "lovely-browser": {
      "type": "http",
      "url": "https://lovelyrouter.com/mcp/browser",
      "headers": {
        "Authorization": "Bearer ${LOVELY_API_KEY}"
      }
    }
  }
}
```

## 2. Example prompt

```text
Open https://news.ycombinator.com in the hosted browser, grab the top 5 Show HN titles and links,
and save a screenshot. Close the browser session when done.
```

## 3. Portable login profiles

Save cookies and local storage after signing in once (`browser_save_profile`) and reuse that profile across future sessions—or export/import it via a single-use link.

- Full walkthrough with real session costs ($0.009 for a 135 s Claude Code session): https://lovelyrouter.com/guides/claude-code-real-browser
- Browser agent & hosted browser docs: https://lovelyrouter.com/browser-agent
