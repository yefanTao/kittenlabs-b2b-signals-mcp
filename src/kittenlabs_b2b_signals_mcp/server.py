"""Lightweight MIT MCP Server wrapping KittenLabs' 3 zero-proxy Apify Actors.

Tools exposed:
1. `get_ats_jobs`             -> kittenlabs/ats-unified-jobs (Greenhouse + Lever + Ashby)
2. `monitor_hiring_changes`   -> kittenlabs/ats-hiring-changes (opened / updated / 2-snapshot closed)
3. `get_sec_edgar_filings`    -> kittenlabs/sec-edgar-filing-events (8-K, 10-K, 10-Q, Form D, S-1, 13F-HR)

Defaults to `outputMode="mcp_summary"` (<= 2 KB) and `maxTotalChargeUsd=0.50` so AI agents
never overflow context windows or trigger runaway spend.
"""

from __future__ import annotations

import json
import os
from typing import Any

import httpx
from mcp.server.fastmcp import FastMCP

APIFY_API_BASE = "https://api.apify.com/v2"
DEFAULT_MAX_CHARGE_USD = float(os.environ.get("KITTENLABS_DEFAULT_MAX_CHARGE_USD", "0.50") or "0.50")

mcp = FastMCP("kittenlabs-b2b-signals")


def _get_apify_token() -> str:
    token = os.environ.get("APIFY_TOKEN", "").strip()
    if not token:
        raise ValueError(
            "Missing APIFY_TOKEN environment variable. Create a free token at https://console.apify.com/settings/integrations"
        )
    return token


async def _run_apify_actor_sync(
    actor_slug: str,
    run_input: dict[str, Any],
    *,
    max_total_charge_usd: float | None = None,
    timeout_secs: int = 120,
) -> dict[str, Any]:
    """Run an Apify Actor synchronously and return its dataset items cleanly."""
    token = _get_apify_token()
    cap = DEFAULT_MAX_CHARGE_USD if max_total_charge_usd is None else max(0.05, float(max_total_charge_usd))
    url = f"{APIFY_API_BASE}/acts/{actor_slug}/run-sync-get-dataset-items"
    params = {
        "token": token,
        "timeout": str(timeout_secs),
        "memory": "256",
        "maxTotalChargeUsd": f"{cap:.2f}",
    }
    async with httpx.AsyncClient(timeout=httpx.Timeout(timeout_secs + 15.0)) as client:
        resp = await client.post(url, params=params, json=run_input)
        resp.raise_for_status()
        items = resp.json()
    return {
        "actor": actor_slug.replace("~", "/"),
        "max_total_charge_usd": cap,
        "item_count": len(items) if isinstance(items, list) else 0,
        "items": items,
    }


@mcp.tool()
async def get_ats_jobs(
    company_domains: list[str],
    query: str | None = None,
    departments: list[str] | None = None,
    remote_types: list[str] | None = None,
    min_salary: float | None = None,
    max_jobs_per_company: int = 15,
    max_total_jobs: int = 50,
    output_mode: str = "mcp_summary",
    max_total_charge_usd: float | None = None,
) -> str:
    """Use this when you need live, normalized job openings from Greenhouse, Lever, or Ashby career boards.

    Pass company domains (e.g. ["stripe.com", "linear.app", "spotify.com"]) to fetch structured jobs
    with normalized salary ranges, remote policy, seniority, and PII-scrubbed descriptions.
    Defaults to output_mode="mcp_summary" (<= 2 KB) for context-safe agent responses.
    """
    payload: dict[str, Any] = {
        "companyDomains": company_domains,
        "outputMode": output_mode if output_mode in {"full", "mcp_summary"} else "mcp_summary",
        "maxJobsPerCompany": max_jobs_per_company,
        "maxTotalJobs": max_total_jobs,
        "includeDescription": output_mode == "full",
    }
    if query:
        payload["query"] = query
    if departments:
        payload["departments"] = departments
    if remote_types:
        payload["remoteTypes"] = remote_types
    if min_salary is not None and min_salary >= 0:
        payload["minSalary"] = min_salary

    result = await _run_apify_actor_sync(
        "kittenlabs~ats-unified-jobs",
        payload,
        max_total_charge_usd=max_total_charge_usd,
    )
    return json.dumps(result, ensure_ascii=False)


@mcp.tool()
async def monitor_hiring_changes(
    company_domains: list[str],
    watchlist_id: str = "mcp-watchlist",
    change_types: list[str] | None = None,
    departments: list[str] | None = None,
    emit_baseline_as_opened: bool = False,
    output_mode: str = "mcp_summary",
    max_total_charge_usd: float | None = None,
) -> str:
    """Use this when you need to monitor hiring velocity or track newly opened, updated, and 2-snapshot-verified closed jobs across Greenhouse, Lever, or Ashby watchlists.

    Persists snapshots per watchlist_id in Apify Key-Value Store and emits only verified changes.
    """
    payload: dict[str, Any] = {
        "watchlistId": watchlist_id,
        "companyDomains": company_domains,
        "emitBaselineAsOpened": emit_baseline_as_opened,
        "outputMode": output_mode if output_mode in {"full", "mcp_summary"} else "mcp_summary",
        "includeDescription": False,
    }
    if change_types:
        payload["changeTypes"] = change_types
    if departments:
        payload["departments"] = departments

    result = await _run_apify_actor_sync(
        "kittenlabs~ats-hiring-changes",
        payload,
        max_total_charge_usd=max_total_charge_usd,
    )
    return json.dumps(result, ensure_ascii=False)


@mcp.tool()
async def get_sec_edgar_filings(
    tickers: list[str] | None = None,
    ciks: list[str] | None = None,
    form_types: list[str] | None = None,
    since_date: str | None = None,
    item_codes: list[str] | None = None,
    max_filings_per_company: int = 10,
    output_mode: str = "mcp_summary",
    max_total_charge_usd: float | None = None,
) -> str:
    """Use this when you need structured SEC EDGAR filing events (8-K, 10-K, 10-Q, Form D, S-1, 13F-HR) by ticker or CIK with decoded 8-K item descriptions from official data.sec.gov JSON.

    Public filing metadata only — not investment advice.
    """
    payload: dict[str, Any] = {
        "tickers": tickers or [],
        "ciks": ciks or [],
        "formTypes": form_types or ["8-K", "10-K", "10-Q", "Form D", "S-1", "13F-HR"],
        "maxFilingsPerCompany": max_filings_per_company,
        "outputMode": output_mode if output_mode in {"full", "mcp_summary"} else "mcp_summary",
    }
    if since_date:
        payload["sinceDate"] = since_date
    if item_codes:
        payload["itemCodes"] = item_codes

    result = await _run_apify_actor_sync(
        "kittenlabs~sec-edgar-filing-events",
        payload,
        max_total_charge_usd=max_total_charge_usd,
    )
    return json.dumps(result, ensure_ascii=False)


def main() -> None:
    mcp.run(transport="stdio")


if __name__ == "__main__":
    main()