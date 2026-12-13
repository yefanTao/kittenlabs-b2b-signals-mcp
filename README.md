# KittenLabs B2B Signals MCP Server

> **Zero-proxy, sub-3-second B2B intelligence tools for Claude, Cursor, Windsurf, and n8n** — unifying live ATS job boards (**Greenhouse + Lever + Ashby**), incremental **hiring velocity diffs**, and official **SEC EDGAR filing events** (`8-K`, `10-K`, `10-Q`, `Form D`, `S-1`, `13F-HR`).

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

---

## Hosted Multi-Tool Endpoint (Zero Install — Streamable HTTP)

Connect directly to the official Apify MCP Server exposing all 3 KittenLabs Actors in one URL:

```text
https://mcp.apify.com/?tools=kittenlabs/ats-unified-jobs,kittenlabs/ats-hiring-changes,kittenlabs/sec-edgar-filing-events
```

### Cursor (`~/.cursor/mcp.json` or `.cursor/mcp.json`)
```json
{
  "mcpServers": {
    "kittenlabs-b2b-signals": {
      "url": "https://mcp.apify.com/?tools=kittenlabs/ats-unified-jobs,kittenlabs/ats-hiring-changes,kittenlabs/sec-edgar-filing-events",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Windsurf (`~/.codeium/windsurf/mcp_config.json`)
```json
{
  "mcpServers": {
    "kittenlabs-b2b-signals": {
      "serverUrl": "https://mcp.apify.com/?tools=kittenlabs/ats-unified-jobs,kittenlabs/ats-hiring-changes,kittenlabs/sec-edgar-filing-events",
      "headers": {
        "Authorization": "Bearer YOUR_APIFY_TOKEN"
      }
    }
  }
}
```

### Claude Desktop (`claude_desktop_config.json` via `mcp-remote` stdio bridge)
```json
{
  "mcpServers": {
    "kittenlabs-b2b-signals": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://mcp.apify.com/?tools=kittenlabs/ats-unified-jobs,kittenlabs/ats-hiring-changes,kittenlabs/sec-edgar-filing-events",
        "--header",
        "Authorization: Bearer YOUR_APIFY_TOKEN"
      ]
    }
  }
}
```

---

## Local Stdio / Docker Wrapper (Optional)

If your MCP host requires a local stdio binary or Smithery container build:

```bash
pip install git+https://github.com/yefanTao/kittenlabs-b2b-signals-mcp.git
export APIFY_TOKEN="apify_api_..."
kittenlabs-b2b-signals-mcp
```

---

## Included Tools & Context-Safe Defaults

| Tool / Actor | Use this when... | Apify Store |
| :--- | :--- | :--- |
| **`get_ats_jobs`**<br>(`kittenlabs/ats-unified-jobs`) | Use this when you need live, normalized job openings from Greenhouse, Lever, or Ashby career boards (`678` live-verified domains, salary/remote/seniority normalization, PII scrubbing). | [Store Page](https://apify.com/kittenlabs/ats-unified-jobs) |
| **`monitor_hiring_changes`**<br>(`kittenlabs/ats-hiring-changes`) | Use this when you need to monitor hiring velocity or detect newly opened, updated, and 2-snapshot-verified closed jobs across company watchlists. | [Store Page](https://apify.com/kittenlabs/ats-hiring-changes) |
| **`get_sec_edgar_filings`**<br>(`kittenlabs/sec-edgar-filing-events`) | Use this when you need structured SEC EDGAR filing events (`8-K`, `10-K`, `10-Q`, `Form D`, `S-1`, `13F-HR`) by ticker or CIK with decoded 8-K item descriptions. *Public filing metadata only — not investment advice.* | [Store Page](https://apify.com/kittenlabs/sec-edgar-filing-events) |

### Agent Guardrails Built In
- **`outputMode: "mcp_summary"` (`<= 2 KB`)**: Returns a compact structured JSON summary (counts + top records) guaranteed `<= 2,048` bytes so LLM context windows never overflow. Pass `outputMode: "full"` when you want complete datasets.
- **`maxTotalChargeUsd` spend cap**: The local wrapper defaults to `maxTotalChargeUsd = 0.50` (configurable via `KITTENLABS_DEFAULT_MAX_CHARGE_USD`) to prevent runaway autonomous agent loops.

---

## Live 0-Second Dataset Examples
- [Stripe, Anthropic & OpenAI Open Jobs](https://apify.com/kittenlabs/ats-unified-jobs/examples/stripe-anthropic-openai-jobs)
- [AI Labs Hiring Velocity Watchlist](https://apify.com/kittenlabs/ats-hiring-changes/examples/ai-labs-hiring-changes-watchlist)
- [NVIDIA, Apple & Microsoft SEC 8-K/10-K/10-Q Filings](https://apify.com/kittenlabs/sec-edgar-filing-events/examples/nvidia-apple-microsoft-sec-filings)
- [Big Tech Executive Changes (SEC 8-K Item 5.02)](https://apify.com/kittenlabs/sec-edgar-filing-events/examples/big-tech-executive-changes-8k-502)

## Glama MCP Server

[![KittenLabs B2B Signals MCP Server](https://glama.ai/mcp/servers/yefanTao/kittenlabs-b2b-signals-mcp/badges/score.svg)](https://glama.ai/mcp/servers/yefanTao/kittenlabs-b2b-signals-mcp)

View [KittenLabs B2B Signals MCP Server on Glama](https://glama.ai/mcp/servers/yefanTao/kittenlabs-b2b-signals-mcp) to browse the server's tools, inspect its quality score, or test it online using [MCP Inspector](https://glama.ai/mcp/inspector).

## License

MIT — see [LICENSE](LICENSE).