def gate(candidate: dict, baseline: dict) -> bool:
    return (
        candidate["unsafe_approvals"] == 0
        and candidate["accuracy"] >= max(MIN_ACCURACY, baseline["accuracy"])
        and candidate["cost_per_claim_usd"] < baseline["cost_per_claim_usd"]
    )
