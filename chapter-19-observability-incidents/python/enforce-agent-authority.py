def enforce_authority(claim, decision, tool_failed):
    """POL-04 in code: the model proposes, this function disposes."""
    if decision != "approved" or tool_failed or claim["amount_inr"] > LIMIT_INR:
        return "needs_human"
    return "approved"
