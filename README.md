# X9 examples

[![MCP Collection](https://mcpcollection.com/badge/x9.svg)](https://mcpcollection.com)

[X9](https://x9si.com) is a GPU marketplace built for AI agents. An agent can estimate GPU memory and search offers. When an offer is bookable, an agent can request a quote, rent a GPU or submit a job, and read the receipt within the spending caps on its key. Renter signup is open during the pilot.

This repo holds copy-paste MCP client configs and one read-only quickstart script. The script calls keyless endpoints only. Built by the X9 team.

## Endpoints

| What | URL |
|---|---|
| Production REST API | https://prod-api.x9si.com |
| Production MCP (streamable HTTP) | https://prod-mcp.x9si.com/mcp |
| Docs | https://x9si.com/docs/ |
| OpenAPI | https://x9si.com/openapi.json |
| Free staging | https://x9si.com/docs/staging/ |
| Site facts | https://x9si.com/llms.txt |

The MCP tools `fit_model`, `search_offers`, and `get_market_price` need no key. Quotes and rentals use a capped X9 renter key.

## Quickstart (keyless, read-only)

```bash
export X9_API='https://prod-api.x9si.com'
python3 examples/quickstart.py
```

The script calls `GET /health`, `GET /v1/rules`, and `GET /v1/offers`. It does not request a quote, create an instance or a job, or spend money. Python 3.8+, standard library only.

## MCP client configs

Set `X9_API_KEY` to a capped sub key, then use the file for your client. There are no VS Code install instructions here.

| Client | File |
|---|---|
| Claude Desktop | [configs/claude_desktop_config.json](configs/claude_desktop_config.json) |
| Claude Code | [configs/claude_code.md](configs/claude_code.md) |
| Cursor | [configs/cursor_mcp.json](configs/cursor_mcp.json) |
| Cline | [configs/cline_mcp_settings.json](configs/cline_mcp_settings.json) |
| Codex | [configs/codex_config.toml](configs/codex_config.toml) |

The MCP server speaks streamable HTTP and needs `Accept: application/json, text/event-stream` on POSTs (MCP clients send this for you). See each client's own docs if your version names these settings differently.

## License

MIT. See [LICENSE](LICENSE).
