# Directory Submission Checklist (Smithery + Official MCP Registry + Discord)

## 1. Smithery (`https://smithery.ai/new`)
- **Repository URL:** `https://github.com/yefanTao/kittenlabs-b2b-signals-mcp`
- **Manifest included:** `smithery.yaml` + `Dockerfile` (verified root paths)
- **Display Name:** `KittenLabs B2B Signals MCP`
- **Short Tagline (<= 100 chars):** `Live Greenhouse/Lever/Ashby jobs, 2-snapshot hiring diffs & SEC EDGAR 8-K/10-K filings (<=2KB MCP)`
- **Categories / Tags:** `b2b`, `recruiting`, `ats`, `finance`, `sec-edgar`, `apify`, `hiring-signals`
- **Icon:** `assets/icon.jpg`
- **Hosted Endpoint Option:** `https://mcp.apify.com/?tools=kittenlabs/ats-unified-jobs,kittenlabs/ats-hiring-changes,kittenlabs/sec-edgar-filing-events`

## 2. Official MCP Registry (`https://registry.modelcontextprotocol.io`)
- **Manifest included:** `server.json` (schema `2025-10-17`)
- **Server Name:** `io.github.yefanTao/kittenlabs-b2b-signals-mcp`
- **Publish via CLI:**
  ```bash
  # Authenticate with GitHub namespace `io.github.yefanTao/*`
  mcp-publisher login github
  mcp-publisher publish
  ```
- **Remote Transport:** `streamable-http` -> `https://mcp.apify.com/?tools=kittenlabs/ats-unified-jobs,kittenlabs/ats-hiring-changes,kittenlabs/sec-edgar-filing-events`

## 3. Apify Discord `#👑promote-yourself` Second-Wave Post Draft
> Shipped an open-source MIT MCP wrapper + Smithery/MCP Registry kit for our 3 zero-proxy Apify Actors (`kittenlabs/ats-unified-jobs`, `kittenlabs/ats-hiring-changes`, `kittenlabs/sec-edgar-filing-events`):
> - New `outputMode: "mcp_summary"` returns `<= 2 KB` structured summaries so Claude/Cursor/Windsurf contexts never blow up
> - Built-in `maxTotalChargeUsd` guardrail for safe autonomous loops
> - One hosted Streamable HTTP URL for all 3 tools + zero-friction configs: https://github.com/yefanTao/kittenlabs-b2b-signals-mcp