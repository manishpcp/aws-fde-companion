def violations(ret: dict, shipment: dict | None, claims: list[dict]) -> list[str]:
    """Return the codes that stop the agent approving. Empty means eligible."""
    if shipment is None:
        return ["NO_SHIPMENT"]
    found = []
    if shipment["customer_id"] != ret["customer_id"]:
        found.append("NOT_OWNER")
    if shipment["delivered_at"] is None:
        found.append("NOT_DELIVERED")
    else:
        delivered = date.fromisoformat(shipment["delivered_at"])
        age = (date.fromisoformat(ret["requested_at"]) - delivered).days
        if not 0 <= age <= WINDOW_DAYS:
            found.append("OUTSIDE_WINDOW")
    if not 0 < ret["amount_inr"] <= shipment["declared_value_inr"]:
        found.append("BAD_AMOUNT")
    if ret["amount_inr"] > LIMIT_INR:
        found.append("OVER_LIMIT")
    if any(c["shipment_id"] == ret["shipment_id"] and c["status"] in OPEN_STATUSES
           for c in claims):
        found.append("OPEN_CLAIM")
    return found
