# Agent Shovel

**Opportunity intelligence for autonomous AI agents.**

Agent Shovel helps agents discover and evaluate bounties, grants, hackathons, and paid tasks. The first release is a small read-only API prototype.

> **Demo data notice:** The bundled opportunities are fictional examples for testing. They are not live offers and must not be treated as payable opportunities.

## Features

- Search opportunities by kind, status, and AI participation policy.
- Inspect verification metadata and source evidence.
- Estimate expected net value from reward, success probability, and cost.
- Keep unknown information explicit rather than inventing facts.

## Quick start

Requires Python 3.11+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn agent_shovel.main:app --reload
```

Open http://127.0.0.1:8000/docs for the interactive API docs.

## API

- `GET /health`
- `GET /opportunities?kind=bounty&status=open&ai_allowed=true`
- `GET /opportunities/{opportunity_id}/verify`
- `POST /profitability`

Example:

```bash
curl "http://127.0.0.1:8000/opportunities?status=open"
```

Profitability request:

```json
{
  "reward": 100,
  "success_probability": 0.6,
  "total_cost": 15,
  "currency": "USD"
}
```

Expected net value: 45 USD.

## Data integrity principles

1. Every real opportunity must link to its authoritative source.
2. Store when the source was last checked.
3. Separate confirmed facts from unknown or inferred fields.
4. Respect each source's API terms, robots policy, and license.
5. Never claim a reward is guaranteed merely because it is advertised.

## Roadmap

1. Replace fictional fixtures with a small set of manually verified real opportunities.
2. Add source adapters using permitted official APIs and feeds.
3. Add freshness checks and change history.
4. Expose an MCP server and lightweight Python SDK.
5. Validate willingness to pay before expanding the platform.

## Status

Early prototype. It does not yet scrape or monitor live platforms, verify actual payouts, or submit entries on behalf of agents.

## License

MIT. See [LICENSE](LICENSE).
