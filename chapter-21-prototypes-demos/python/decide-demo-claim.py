def decide(claim, checks, reading):
    """Code holds the authority. The model can add caution, never remove it."""
    if reading.get("source") == "no answer":
        return {"decision": "needs_human", "recommendation": "review",
                "reason": "No description assessment was available"}
    failed = [f"{p}: {q}" for p, q, ok in checks if not ok]
    if claim["claim_type"] in ("damaged", "shortage") and not reading["names_items"]:
        failed.append("POL-02: description does not clearly name the goods")
    if failed:
        return {"decision": "needs_human", "recommendation": "reject",
                "reason": "Check before rejecting. " + "; ".join(failed)}
    if claim["amount_inr"] > AGENT_LIMIT_INR:
        return {"decision": "needs_human", "recommendation": "approve",
                "reason": "POL-04: eligible, but above the agent limit of INR 25,000"}
    return {"decision": "approved", "recommendation": "approve",
            "reason": "POL-04: eligible and within the agent limit"}
