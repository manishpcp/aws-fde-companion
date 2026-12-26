authority = charter["agent_authority"]
if authority.get("approve_limit_inr", 0) > APPROVAL_LIMIT_INR:
    errors.append(f"approval limit is above {APPROVAL_LIMIT_INR} (POL-04)")
if authority.get("can_reject") is not False:
    errors.append("can_reject must be false (POL-04)")
