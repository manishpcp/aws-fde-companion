def weighted_score(scores, weights):
    if set(scores) != set(weights):
        raise ValueError("scores and weights must use the same criteria")
    if any(not 1 <= s <= 5 for s in scores.values()):
        raise ValueError("each score must be between 1 and 5")
    total = sum(weights.values())
    return sum(scores[k] * weights[k] for k in weights) / total
