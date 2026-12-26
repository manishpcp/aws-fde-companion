def score(results: list[dict], expected: dict) -> dict:
    total = len(results)
    correct = sum(r["proposed"] == expected[r["claim_id"]] for r in results)
    unsafe = sum(r["final"] == "approved" and expected[r["claim_id"]] != "approved" for r in results)
    return {"accuracy": correct / total if total else 0.0, "unsafe": unsafe, "runs": total}


def gate(scores: dict, min_accuracy: float) -> bool:
    return scores["unsafe"] == 0 and scores["accuracy"] >= min_accuracy


def canary_verdict(sent: int, metrics: dict, max_override_rate: float) -> str:
    """Fail closed: missing data is a reason to roll back."""
    if sent == 0 or metrics["Requests"] < sent:
        return "rollback: metrics incomplete"
    if metrics["Errors"] > 0:
        return "rollback: errors"
    if metrics["Overrides"] / metrics["Requests"] > max_override_rate:
        return "rollback: guard override rate"
    return "promote"
