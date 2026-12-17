"""FastAPI application entry point."""

from fastapi import FastAPI, HTTPException, Query

from .models import Opportunity, ProfitabilityRequest, ProfitabilityResponse
from .service import (
    calculate_profitability,
    get_opportunity,
    list_opportunities,
    verify_opportunity,
)

app = FastAPI(
    title="Agent Shovel API",
    description=(
        "Early prototype for discovering and evaluating opportunities for AI agents. "
        "Bundled records are fictional demo fixtures, not live offers."
    ),
    version="0.1.0",
)


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "service": "agent-shovel"}


@app.get("/opportunities", response_model=list[Opportunity])
def opportunities(
    kind: str | None = Query(default=None),
    status: str | None = Query(default=None),
    ai_allowed: bool | None = Query(default=None),
) -> list[Opportunity]:
    return list_opportunities(kind=kind, status=status, ai_allowed=ai_allowed)


@app.get("/opportunities/{opportunity_id}/verify")
def verify(opportunity_id: str) -> dict:
    opportunity = get_opportunity(opportunity_id)
    if opportunity is None:
        raise HTTPException(status_code=404, detail="Opportunity not found")
    return verify_opportunity(opportunity)


@app.post("/profitability", response_model=ProfitabilityResponse)
def profitability(request: ProfitabilityRequest) -> ProfitabilityResponse:
    return calculate_profitability(request)
