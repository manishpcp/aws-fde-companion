def to_claim(line: str) -> dict:
    parts = line.split("|")
    if len(parts) != 8:
        raise RowError("column_count")
    claim_no, consignment, party, typ, paise, status, filed, remarks = (
        p.strip() for p in parts
    )
    ids = {"claim_id": claim_no, "shipment_id": consignment, "customer_id": party}
    for field, value in ids.items():
        if not re.fullmatch(ID_PATTERNS[field], value):
            raise RowError(f"bad_{field}")
    if typ not in TYPES:
        raise RowError("unknown_type")
    if status not in STATUSES:
        raise RowError("unknown_status")
    if not re.fullmatch(r"\d+", paise) or int(paise) == 0 or int(paise) % 100:
        raise RowError("bad_amount")
    try:
        filed_at = datetime.strptime(filed, "%d%m%Y").date().isoformat()
    except ValueError:
        raise RowError("bad_date") from None
    if not remarks:
        raise RowError("empty_description")
    return {
        **ids,
        "claim_type": TYPES[typ],
        "amount_inr": int(paise) // 100,
        "status": STATUSES[status],
        "filed_at": filed_at,
        "description": remarks,
    }
