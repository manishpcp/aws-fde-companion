def guard(proposed: str, claim: dict, shipment: dict) -> tuple[str, list[str]]:
    """Return the final decision and the reasons for overriding the model."""
    if proposed == "needs_human":
        return "needs_human", []
    if proposed != "approved":
        return "needs_human", ["POL-04 the agent cannot reject"]
    failures = eligibility_failures(claim, shipment)
    if claim["amount_inr"] > LIMIT_INR:
        failures.append("POL-04 above agent authority")
    return ("needs_human", failures) if failures else ("approved", [])
