def publish(events, entries: list[dict]) -> None:
    for start in range(0, len(entries), 10):
        result = events.put_events(Entries=entries[start : start + 10])
        if result["FailedEntryCount"]:
            # Raising makes Lambda retry the whole file; consumers are idempotent.
            raise RuntimeError(f"{result['FailedEntryCount']} events not accepted")
