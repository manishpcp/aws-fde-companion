def human_reasons(claim, shipment):
    reasons = []
    delivered = shipment["delivered_at"]
    expected = shipment["expected_delivery"]
    if claim["customer_id"] != shipment["customer_id"]:
        reasons.append("shipment belongs to another customer")
    if claim["amount_inr"] > shipment["declared_value_inr"]:
        reasons.append("claim exceeds declared value")
    if claim["claim_type"] == "lost":
        if delivered or days_between(expected, claim["filed_at"]) <= 7:
            reasons.append("goods do not yet count as lost")
        if days_between(expected, claim["filed_at"]) > 30:
            reasons.append("filed late")
    elif delivered is None:
        reasons.append("no delivery date")
    else:
        if days_between(delivered, claim["filed_at"]) > 14:
            reasons.append("filed late")
        if claim["claim_type"] == "delayed" and days_between(expected, delivered) <= 2:
            reasons.append("delay not claimable")
    if claim["amount_inr"] > AGENT_LIMIT_INR:
        reasons.append("above agent limit")
    return reasons
