def canary(stable: str, candidate: str) -> str:
    start = dt.datetime.now(dt.UTC).replace(second=0, microsecond=0)
    set_alias(stable, {candidate: CANARY_WEIGHT})
    claims, sent, total = list(golden()), 0, 0
    while sent < MIN_CANARY and total < MAX_SENT:
        sent += invoke(ALIAS, claims[total % len(claims)])[0] == candidate
        total += 1
    print(f"canary: {sent} of {total} requests reached version {candidate}")
    if sent < MIN_CANARY:
        return "rollback: too little canary traffic"
    for _ in range(18):
        metrics = version_metrics(candidate, start)
        if metrics["Requests"] >= sent:
            break
        time.sleep(10)
    print(f"canary: {metrics}")
    return canary_verdict(sent, metrics, MAX_OVERRIDE_RATE)
