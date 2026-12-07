# Claude Code

Production MCP: https://prod-mcp.x9si.com/mcp (see https://x9si.com/llms.txt).

```bash
claude mcp add --transport http x9 https://prod-mcp.x9si.com/mcp   --header "Authorization: Bearer $X9_API_KEY"
```
`X9_API_KEY` must be a capped sub key (x9k_...), never the owner key.

Check signup.host_open and signup.host_invite_required in GET /health for current public host signup. See https://x9si.com/hosts/.
