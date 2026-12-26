def guard(claim, decision, decided_by, mode):
    """Return (status_code, message) to refuse a decision, or None to allow it."""
    if decision not in {"approved", "rejected", "needs_human"}:
        return 400, "unknown decision"
    if claim["status"] not in OPEN:
        return 409, "claim already decided"
    if decided_by != "agent" or decision == "needs_human":
        return None
    if decision == "rejected":
        return 403, "the agent can never reject"
    if mode != "auto":
        return 409, "agent approvals are paused"
    if int(claim["amount_inr"]) > AGENT_LIMIT_INR:
        return 403, "above the agent approval limit"
    return None
