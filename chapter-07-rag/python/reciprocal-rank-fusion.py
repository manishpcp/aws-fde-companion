def rrf(rankings, k=60):
    scores = {}
    for ranking in rankings:
        for rank, policy_id in enumerate(dict.fromkeys(ranking), start=1):
            scores[policy_id] = scores.get(policy_id, 0.0) + 1.0 / (k + rank)
    return sorted(scores, key=lambda pid: (-scores[pid], pid))
