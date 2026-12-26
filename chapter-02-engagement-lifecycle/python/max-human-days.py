def max_human_days(model):
    """Days the human path must stay under for the average to hit target."""
    share = model["agent_share"]
    if not 0 <= share < 1:
        raise ValueError("agent_share must be at least 0 and below 1")
    return (model["target_days"] - share * model["agent_days"]) / (1 - share)
