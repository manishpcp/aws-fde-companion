def project(v, months=HORIZON_MONTHS):
    """Return (cumulative net, payback month or None) including adoption ramp."""
    m = monthly(v)
    ai_cost = v["claims_per_month"] * v["ai_cost_per_claim_inr"]
    total = -v["build_cost_inr"]
    payback = None
    for month in range(1, months + 1):
        ramp = min(1.0, month / max(v["ramp_months"], 1))
        total += ramp * (m["cash"] - m["leakage"] - ai_cost)
        total -= v["platform_cost_inr"]
        if payback is None and total >= 0:
            payback = month
    return total, payback
