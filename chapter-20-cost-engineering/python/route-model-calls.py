def decide_routed(claim, shipment, client, models, prices):
    result = {"decision": "needs_human", "cost_usd": 0.0, "calls": 0, "cache_read": 0}
    if check(claim, shipment):
        return result  # Code settles it: no tokens spent.
    if claim["claim_type"] in ("lost", "delayed"):
        result["decision"] = "approved"
        return result
    for tier in ("small", "large"):  # Escalate only when unsure.
        answer, usage = ask(
            client, models[tier], DESCRIPTION_PROMPT, claim["description"]
        )
        result["cost_usd"] += call_cost(usage, prices[tier])
        result["calls"] += 1
        if answer.get("specific") in ("yes", "no"):
            if answer["specific"] == "yes":
                result["decision"] = "approved"
            break
    return result
