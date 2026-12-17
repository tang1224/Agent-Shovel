"""API data models."""

from typing import Literal

from pydantic import BaseModel, Field

OpportunityKind = Literal["bounty", "hackathon", "grant", "task"]
OpportunityStatus = Literal["open", "closed", "unknown"]
VerificationStatus = Literal["confirmed", "partial", "unknown"]


class Opportunity(BaseModel):
    id: str
    title: str
    description: str
    kind: OpportunityKind
    status: OpportunityStatus
    source_url: str
    reward_amount: float | None = None
    reward_currency: str | None = None
    deadline: str | None = None
    ai_allowed: bool | None = None
    eligibility: str = "unknown"
    payout_terms: str = "unknown"
    submission_limit: str = "unknown"
    last_checked: str | None = None
    verification_status: VerificationStatus = "unknown"
    is_demo: bool = True


class ProfitabilityRequest(BaseModel):
    reward: float = Field(ge=0)
    success_probability: float = Field(ge=0, le=1)
    total_cost: float = Field(ge=0)
    currency: str = "USD"


class ProfitabilityResponse(BaseModel):
    expected_gross: float
    total_cost: float
    expected_net: float
    currency: str
