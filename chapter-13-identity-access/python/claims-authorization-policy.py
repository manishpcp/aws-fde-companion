from datetime import date
from decimal import Decimal

AGENT_LIMIT_INR = 25_000
HANDLER_GROUP = "claims-handlers"
VALID_CLAIM_TYPES = {"damaged", "lost", "delayed", "shortage"}


def is_positive_rupee_amount(value):
    # JSON integers and whole DynamoDB Decimal values represent rupees.
    if type(value) is int:
        return value > 0
    return (isinstance(value, Decimal) and value.is_finite()
            and value > 0 and value == value.to_integral_value())


def eligibility_problem(claim, shipment):
    """Return a reason code if POL-01 or POL-03 fails, otherwise None."""
    if claim["customer_id"] != shipment["customer_id"]:
        return "not_your_shipment"
    claim_type = claim["claim_type"]
    if claim_type not in VALID_CLAIM_TYPES:
        return "unknown_claim_type"
    amount = claim["amount_inr"]
    declared = shipment["declared_value_inr"]
    if not is_positive_rupee_amount(amount) or not is_positive_rupee_amount(declared):
        return "invalid_amount"
    if amount > declared:
        return "above_declared_value"
    try:
        filed = date.fromisoformat(claim["filed_at"])
        expected = date.fromisoformat(shipment["expected_delivery"])
        delivered_on = shipment["delivered_at"]
        delivered = date.fromisoformat(delivered_on) if delivered_on is not None else None
    except (TypeError, ValueError):
        return "invalid_date"
    if claim_type == "lost":
        if delivered is not None or (filed - expected).days < 7:
            return "not_lost"
        return "filed_late" if (filed - expected).days > 30 else None
    if delivered is None:
        return "not_delivered"
    age = (filed - delivered).days
    if age < 0:
        return "filed_before_delivery"
    if age > 14:
        return "filed_late"
    if claim_type == "delayed" and (delivered - expected).days <= 2:
        return "not_late_enough"
    return None


def authorise_decision(groups, decided_by, decision, claim, shipment):
    """Return (http_status, reason_code). Deny by default."""
    if HANDLER_GROUP not in groups:
        return 403, "user_not_a_claims_handler"
    if decided_by != "agent":
        return 403, "decided_by_mismatch"
    if decision == "rejected":
        return 403, "agent_cannot_reject"
    if decision == "needs_human":
        return 200, "escalated"
    if decision != "approved":
        return 400, "unknown_decision"
    problem = eligibility_problem(claim, shipment)
    if problem:
        return 403, problem
    if claim["amount_inr"] > AGENT_LIMIT_INR:
        return 403, "above_agent_limit"
    return 200, "approved_within_limit"
