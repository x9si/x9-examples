# X9 examples: let your agent rent a GPU inside a hard spend cap

[X9](https://x9si.com) is a GPU marketplace built for AI agents. An agent can estimate GPU memory and search offers. When an offer is bookable, an agent can request a quote, rent a GPU or submit a job, and read the receipt within the spending caps on its key. Renter signup is open during the pilot.

This repo holds copy-paste MCP client configs and one read-only quickstart script. Built by the X9 team.

Check signup.host_open and signup.host_invite_required in GET /health for current public host signup. See https://x9si.com/hosts/.

## Where things are
| What | URL |
|---|---|
| MCP server (streamable HTTP) | `https://prod-mcp.x9si.com/mcp` |
| REST API base | `https://prod-api.x9si.com` |
| Whole API in one text file | https://x9si.com/llms.txt |
| OpenAPI 3.1, every route | https://x9si.com/openapi.json |
| Rules as JSON (fees, identity check, countries, refunds) | https://x9si.com/rules.json |
| API reference | https://x9si.com/docs/ |
| How agents use X9 | https://x9si.com/agents/ |

Production MCP: https://prod-mcp.x9si.com/mcp. Production REST API: https://prod-api.x9si.com. search_offers, fit_model and get_market_price need no key. For quotes and rentals add the header `Authorization: Bearer <capped X9 API key>`. Whether an offer is bookable can change; check `GET /v1/offers`.

## The six call agent flow (from llms.txt)
1. `GET /v1/offers` (no key): every live offer, all in price per hour
2. `POST /v1/quotes {offer_id, max_runtime_s, image}`: a free quote, maximum hold shown
3. `POST /v1/instances {quote_id}`: holds the worst case, starts the box
4. `GET /v1/resources/{id}?wait_s=60`: long poll until status is `running`
5. `POST /v1/resources/{id}/actions {action:"stop"}`: settles compute and releases unused compute funds
6. `GET /v1/receipts/{id}`: charges, totals, end reason and recorded breakdowns

## Spend caps
Your owner key mints a sub key for the agent with `POST /v1/keys`. The caps are checked in the same database transaction as the charge, so the key can never spend past them or raise its own caps. Caps: `lifetime_usd`, `hourly_usd`, `max_gpu_class`, `expires_at`. **Give your agent a capped sub key, never the owner key.**

A rental quote is free and shows the maximum hold. Every write needs an `Idempotency-Key`; any POST accepts `?dry_run=true` (nothing changes).

## Quickstart (read-only plus a free quote)
```bash
export X9_API='https://prod-api.x9si.com'
# optional, only needed for the quote step: a capped sub key (x9k_...)
export X9_API_KEY='x9k_...'
python3 examples/quickstart.py
```
The script calls `GET /health`, `GET /v1/rules`, `GET /v1/offers?fields=compact`, and, when `X9_API_KEY` is set, `POST /v1/quotes?dry_run=true`. It never creates an instance or a job and never spends money. Python 3.8+, standard library only.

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

## Fair dealing
No exclusivity, no penalty for working with other marketplaces, and no exit fee. `GET /v1/account/export` returns many account records.

## Billing, in short
You pay from when X9 first sees your machine running, but only once it passes the GPU check and is ready. Startup and downloads before X9 sees it running are free. If it never becomes ready, you pay nothing. Broken time is generally left unbilled. Opening compute and qualifying silence on resold boxes can be billed. See `GET /v1/rules`.

## License
MIT. See [LICENSE](LICENSE).
