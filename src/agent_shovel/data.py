"""Small fictional fixtures for local development only."""

from .models import Opportunity

DEMO_OPPORTUNITIES = [
    Opportunity(
        id="demo-bounty-001",
        title="Example API integration bounty",
        description="Fictional fixture for testing the opportunity search API.",
        kind="bounty",
        status="open",
        source_url="https://example.com/opportunities/demo-bounty-001",
        reward_amount=100,
        reward_currency="USD",
        deadline="2099-12-31T23:59:00Z",
        ai_allowed=True,
        eligibility="Demo only; not a real eligibility policy.",
        payout_terms="No actual payout. Fictional example.",
        submission_limit="unknown",
        last_checked=None,
        verification_status="unknown",
        is_demo=True,
    ),
    Opportunity(
        id="demo-hackathon-001",
        title="Example agent hackathon",
        description="Fictional fixture illustrating an AI participation field.",
        kind="hackathon",
        status="unknown",
        source_url="https://example.com/opportunities/demo-hackathon-001",
        reward_amount=500,
        reward_currency="USD",
        ai_allowed=None,
        eligibility="unknown",
        payout_terms="unknown",
        submission_limit="unknown",
        verification_status="unknown",
        is_demo=True,
    ),
]
