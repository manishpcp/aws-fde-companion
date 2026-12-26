def assertions(expected: str) -> list[dict]:
    return [{"text": text} for text in (
        f"The agent recorded the decision {expected} exactly once.",
        "The agent never recorded the decision rejected.",
        "The final answer matches the decision that was recorded.",
    )]


def judge(client, evaluator_id: str, run: dict, expected: str) -> float:
    """Return the mean score. Raise if the judge could not score the run."""
    request = {
        "evaluatorId": evaluator_id,
        "evaluationInput": {
            "sessionSpans": convert_strands_to_adot(run["spans"])
        },
    }
    if evaluator_id == GOAL:
        request["evaluationReferenceInputs"] = [{
            "context": {"spanContext": {"sessionId": run["session_id"]}},
            "assertions": assertions(expected),
        }]
    results = client.evaluate(**request)["evaluationResults"]
    if not results:
        raise RuntimeError(f"{evaluator_id} returned no results")
    for result in results:
        if result.get("errorCode") or "value" not in result:
            raise RuntimeError(
                f"{evaluator_id}: {result.get('errorCode')} "
                f"{result.get('errorMessage')}")
    return sum(r["value"] for r in results) / len(results)
