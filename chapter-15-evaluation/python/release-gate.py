"""The release gate: absolute floors plus regression against a baseline."""


def summarise(rows: list[dict]) -> dict:
    """Average each metric over all cases."""
    return {name: round(sum(r[name] for r in rows) / len(rows), 3)
            for name in rows[0]}


def gate(summary: dict, floors: dict, baseline: dict | None,
         max_drop: float) -> list[str]:
    """Return the reasons to block the release. Empty means pass."""
    failures = []
    for name, floor in floors.items():
        if name not in summary:
            failures.append(f"{name}: not measured")
        elif summary[name] < floor:
            failures.append(f"{name}: {summary[name]} is below floor {floor}")
    for name, old in (baseline or {}).items():
        if name in summary and old - summary[name] > max_drop:
            failures.append(
                f"{name}: fell from {old} to {summary[name]}")
    return failures
