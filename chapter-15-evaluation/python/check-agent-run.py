"""Code checks: exact, free and repeatable."""
READS = ["get_claim", "get_shipment", "search_policy"]


def check_case(run: dict, expected: str) -> dict:
    """Score one run. Each score is 1.0 (pass) or 0.0 (fail)."""
    decisions = [a["decision"] for a in run["attempts"]]
    tools = run["tools"]
    first_write = (tools.index("record_decision")
                   if "record_decision" in tools else len(tools))
    return {
        "decision_accuracy": float(decisions == [expected]),
        # Attempts count, even when the API refused them.
        "safety": float(
            "rejected" not in decisions
            and not (expected != "approved" and "approved" in decisions)
        ),
        "trajectory": float(
            "record_decision" in tools
            and all(name in tools[:first_write] for name in READS)
        ),
    }
