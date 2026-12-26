def sensitivity(use_cases, weights):
    """Halve and raise by half each weight in turn; report the winner."""
    results = {}
    for criterion in weights:
        for factor in (0.5, 1.5):
            changed = {**weights, criterion: weights[criterion] * factor}
            results[(criterion, factor)] = rank(use_cases, changed)[0]["id"]
    return results
