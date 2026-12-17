"""Business logic for opportunity discovery and verification."""

from .data import DEMO_OPPORTUNITIES
from .models import Opportunity, ProfitabilityRequest, ProfitabilityResponse


def list_opportunities(
    kind: str | None = None,
    status: str | None = None,
    ai_allowed: bool | None = None,
) -> list[Opportunity]:
    items = DEMO_OPPORTUNITIES
    if kind is not None:
        items = [item for item in items if item.kind == kind]
    if status is not None:
        items = [item for item in items if item.status == status]
    if ai_allowed is not None:
        items = [item for item in items if item.ai_allowed is ai_allowed]
    return items


def get_opportunity(opportunity_id: str) -> Opportunity | None:
    return next((item for item in DEMO_OPPORTUNITIES if item.id == opportunity_id), None)


def verify_opportunity(opportunity: Opportunity) -> dict:
    """Return explicit verification metadata; fixtures are never marked verified."""
    return {
        "opportunity_id": opportunity.id,
        "verification_status": opportunity.verification_status,
        "source_url": opportunity.source_url,
        "last_checked": opportunity.last_checked,
        "is_demo": opportunity.is_demo,
        "warning": (
            "Fictional demo data. This record is not a live or payable opportunity."
            if opportunity.is_demo
            else "Only fields supported by source evidence should be treated as confirmed."
        ),
        "unknown_fields": [
            field
            for field, value in {
                "ai_allowed": opportunity.ai_allowed,
                "deadline": opportunity.deadline,
                "eligibility": (
                    None if opportunity.eligibility != "unknown" else opportunity.eligibility
                ),
                "payout_terms": (
                    None if opportunity.payout_terms != "unknown" else opportunity.payout_terms
                ),
                "submission_limit": (
                    None
                    if opportunity.submission_limit != "unknown"
                    else opportunity.submission_limit
                ),
            }.items()
            if value is None
        ],
    }


def calculate_profitability(
    request: ProfitabilityRequest,
) -> ProfitabilityResponse:
    expected_gross = request.reward * request.success_probability
    return ProfitabilityResponse(
        expected_gross=round(expected_gross, 2),
        total_cost=round(request.total_cost, 2),
        expected_net=round(expected_gross - request.total_cost, 2),
        currency=request.currency,
    )
