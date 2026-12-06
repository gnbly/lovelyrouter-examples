# Lovely Router examples

[![Lovely Router MCP connector](https://glama.ai/mcp/connectors/com.lovelyrouter/mcp/badges/score.svg)](https://glama.ai/mcp/connectors/com.lovelyrouter/mcp)

Small, runnable examples for [Lovely Router](https://lovelyrouter.com): two remote MCP servers (data tools + hosted cloud browser), pay-per-result web data tools, a browser agent, video character swap, plus Claude, GPT, Gemini and hosted open-weight models on one prepaid key.

Each folder has a README, runs with one command and prints what the run cost (or, where the API response has no cost field, the request id to look the charge up). Create a key at https://lovelyrouter.com/signup (top up from $5, no subscription; see https://lovelyrouter.com/pricing), then:

```bash
export LOVELY_API_KEY=lr-...
cd mcp/python-mcp-client && pip install -r requirements.txt && python main.py
```

## Remote MCP servers

- `https://lovelyrouter.com/mcp` — web search, page reading (`web_fetch`), the data tool catalog (`suggest_tools`, `get_tool`, `run_tool`), browser agent and image generation.
- `https://lovelyrouter.com/mcp/browser` — hosted cloud browser your own agent drives directly, with portable encrypted login profiles.

| Example | What it shows | Cost of our test run |
| --- | --- | --- |
| [mcp/hosted-browser-claude-code.md](mcp/hosted-browser-claude-code.md) | Give Claude Code / Cursor a hosted browser with portable login profiles | ~$0.009 / 135 s session |
| [mcp/claude-code.md](mcp/claude-code.md) | Add the data-tools & web-search MCP server to Claude Code | setup only |
| [mcp/cursor.md](mcp/cursor.md) | Add the server to Cursor (`~/.cursor/mcp.json`) | setup only |
| [mcp/python-mcp-client](mcp/python-mcp-client) | List the tools and call `web_search` with the `mcp` Python SDK | $0.0009 |

The [`.mcp.json`](.mcp.json) at the root of this repo is the Cursor config for the server.

## Data tools, browser agent & video APIs (REST)

| Example | What it shows | Cost / billing |
| --- | --- | --- |
| [data-tools/google-maps-leads-csv](data-tools/google-maps-leads-csv) | Google Maps businesses with emails, verified, saved as CSV | $0.00855 |
| [browser-agent/form-fill-python](browser-agent/form-fill-python) | Browser agent fills and submits a public test form, returns JSON | $0.03 |
| [video/character-swap-python](video/character-swap-python) | Swap a reference character into a video clip, keeping motion and audio | per swapped second |

## LLM APIs & self-hosted chat UIs

The same key works with the official Anthropic, OpenAI and Google GenAI SDKs plus Open WebUI, LibreChat and SillyTavern—change only the base URL and key.

| Example | What it shows | Notes |
| --- | --- | --- |
| [llm/claude-messages-python](llm/claude-messages-python) | Native Anthropic SDK with prompt caching, prints cache read/write tokens | request ids printed |
| [llm/openai-node](llm/openai-node) | Official OpenAI Node SDK, streaming with token usage | request id printed |
| [llm/gemini-native-python](llm/gemini-native-python) | Official `google-genai` Python SDK pointed at `https://lovelyrouter.com` | prints input/output tokens |
| [llm/open-webui-librechat](llm/open-webui-librechat) | Drop-in Docker Compose for Open WebUI and `librechat.yaml` | auto-fetches `/v1/models` |

Docs: https://lovelyrouter.com/docs · Machine-readable: https://lovelyrouter.com/llms.txt · Prices: https://lovelyrouter.com/pricing · Changelog: https://lovelyrouter.com/changelog

## Contributing

Contributions that add an example are welcome. Keep it under 100 lines, read the key from `LOVELY_API_KEY`, print what the run cost (or request id), and include a short README.

## License

[MIT](LICENSE)
