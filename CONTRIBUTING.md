# Contributing

Thanks for helping improve Agent Shovel.

## Development

- Python 3.11+
- Create a virtual environment.
- Install with `pip install -e ".[dev]"`.
- Run tests with `pytest`.
- Run lint with `ruff check .`.

## Data quality rules

- Link every real listing to its authoritative source.
- Record a last-checked timestamp.
- Use `unknown` when eligibility, AI policy, payout, or status cannot be confirmed.
- Do not bypass platform terms or access controls.
- Do not represent demo fixtures as real opportunities.

Please open an issue before making large architectural changes.
