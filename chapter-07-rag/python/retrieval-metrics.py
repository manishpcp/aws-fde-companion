def first_hit_rank(ranked_ids, expected):
    for rank, policy_id in enumerate(dict.fromkeys(ranked_ids), start=1):
        if policy_id in expected:
            return rank
    return None


def summarise(ranks):
    total = len(ranks)
    return {
        "hit@1": sum(1 for r in ranks if r == 1) / total,
        "hit@3": sum(1 for r in ranks if r and r <= 3) / total,
        "mrr": sum(1 / r for r in ranks if r) / total,
    }
