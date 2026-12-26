def rank(use_cases, weights):
    rows = [
        {
            "id": u["id"],
            "name": u["name"],
            "score": round(weighted_score(u["scores"], weights), 2),
            "failed": failed_gates(u),
        }
        for u in use_cases
    ]
    # Anything that fails a gate sorts below everything that passes.
    return sorted(rows, key=lambda r: (bool(r["failed"]), -r["score"], r["id"]))
