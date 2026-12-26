def canary(stable: str, candidate: str) -> str:
    import uuid

    run_id = uuid.uuid4().hex
    claims = list(golden())
    if not claims:
        return "rollback: no probe cases"
    set_alias(stable, {candidate: CANARY_WEIGHT})
    counts = {"Requests": 0, "Errors": 0, "Overrides": 0}
    for index in range(MAX_SENT):
        case = claims[index % len(claims)]
        version, response = invoke(ALIAS, case, dry_run=True, canary_run_id=run_id)
        if version != candidate:
            continue
        if (response.get("canary_run_id") != run_id
                or not isinstance(response.get("overrides"), list)):
            return "rollback: invalid probe response"
        counts["Requests"] += 1
        counts["Overrides"] += bool(response["overrides"])
        if counts["Requests"] >= MIN_CANARY:
            return canary_verdict(MIN_CANARY, counts, MAX_OVERRIDE_RATE)
    return "rollback: too little canary traffic"
