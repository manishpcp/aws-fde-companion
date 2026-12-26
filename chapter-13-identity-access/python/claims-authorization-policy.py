AGENT_LIMIT_INR = 25_000
HANDLER_GROUP = "claims-handlers"


def eligibility_problem(claim, shipment):
    """Return a reason code if POL-01 or POL-03 fails, otherwise None."""
    if claim["customer_id"] != shipment["customer_id"]:
        return "not_your_shipment"
    if claim["amount_inr"] > shipment["declared_value_inr"]:
        return "above_declared_value"
    filed = date.fromisoformat(claim["filed_at"])
    expected = date.fromisoformat(shipment["expected_delivery"])
    delivered = shipment["delivered_at"]
    if claim["claim_type"] == "lost":
        if delivered or (filed - expected).days < 7:
            return "not_lost"
        return "filed_late" if (filed - expected).days > 30 else None
    if not delivered:
        return "not_delivered"
    delivered = date.fromisoformat(delivered)
    if (filed - delivered).days > 14:
        return "filed_late"
    if claim["claim_type"] == "delayed" and (delivered - expected).days <= 2:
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
