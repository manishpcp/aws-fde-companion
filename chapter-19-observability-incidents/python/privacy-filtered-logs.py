def log(event, **fields):
    """Write one JSON log line. Fields outside the allow-list are dropped."""
    record = {"event": event}
    record.update({k: v for k, v in fields.items() if k in SAFE_FIELDS})
    print(json.dumps(record))
