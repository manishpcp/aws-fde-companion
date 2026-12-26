def decide(case: dict) -> tuple[str, str]:
    """Approval gate. Returns (decision, reason); never returns 'rejected'."""
    claim = case["claim"]
    if case["failures"]:
        return "needs_human", "Recommend rejection. " + "; ".join(case["failures"])

    triage, fraud = case.get("triage"), case.get("fraud")
    if triage is None or fraud is None:
        return "needs_human", "A check did not complete"
    if claim["claim_type"] in ("damaged", "shortage") and not triage["names_goods"]:
        return "needs_human", "POL-02: description does not name the goods"
    if case["signals"] or not fraud["consistent"]:
        flags = case["signals"] or ["description conflicts with the claim facts"]
        return "needs_human", "Fraud check: " + "; ".join(flags)
    if claim["amount_inr"] > AGENT_LIMIT_INR:
        return "needs_human", "POL-04: above the agent approval limit"
    return "approved", "Passed POL-01 to POL-04 checks"
