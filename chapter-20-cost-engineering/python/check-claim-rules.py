def check(claim: dict, shipment: dict) -> str | None:
    """Return why a human is needed, or None if the rules pass."""
    filed = date.fromisoformat(claim["filed_at"])
    expected = date.fromisoformat(shipment["expected_delivery"])
    delivered = shipment["delivered_at"]

    if claim["customer_id"] != shipment["customer_id"]:
        return "POL-01: shipment does not belong to claimant"
    if claim["amount_inr"] > shipment["declared_value_inr"]:
        return "POL-01: amount exceeds declared value"
    if claim["claim_type"] == "lost":
        if delivered is not None:
            return "POL-03: shipment was delivered"
        if not 7 <= (filed - expected).days <= 30:
            return "POL-01/03: outside the lost-goods window"
    else:
        if delivered is None:
            return "POL-01: no delivery recorded"
        arrived = date.fromisoformat(delivered)
        if not 0 <= (filed - arrived).days <= 14:
            return "POL-01: outside the 14-day filing window"
        if claim["claim_type"] == "delayed" and (arrived - expected).days <= 2:
            return "POL-03: not more than 2 days late"
    if claim["amount_inr"] > APPROVAL_LIMIT_INR:
        return "POL-04: above the agent's approval limit"
    return None
