def monthly(v):
    """Steady-state figures for one month."""
    claims = v["claims_per_month"]
    agent = claims * v["agent_share"]
    hours_today = claims * v["minutes_today"] / 60
    hours_after = (agent * v["minutes_agent_claim"]
                   + (claims - agent) * v["minutes_assisted_claim"]) / 60
    hours_saved = hours_today - hours_after
    capacity = hours_saved * v["cost_per_hour_inr"]
    cash = capacity * v["realisable_share"]
    leakage = agent * v["extra_error_rate"] * v["agent_amount_inr"]
    run_cost = claims * v["ai_cost_per_claim_inr"] + v["platform_cost_inr"]
    return {"hours_saved": hours_saved, "capacity": capacity, "cash": cash,
            "leakage": leakage, "run_cost": run_cost,
            "net": cash - leakage - run_cost}
