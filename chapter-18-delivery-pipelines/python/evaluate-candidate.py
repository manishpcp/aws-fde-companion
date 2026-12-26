def evaluate(version: str) -> bool:
    expected = golden()
    results = [invoke(version, claim_id)[1] for claim_id in expected for _ in range(EVAL_REPEATS)]
    scores = score(results, expected)
    print(f"gate: version {version} {scores}")
    return gate(scores, MIN_ACCURACY)
