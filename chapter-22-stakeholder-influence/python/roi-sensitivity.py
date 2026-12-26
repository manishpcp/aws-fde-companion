def sensitivity(data):
    """Move one input at a time; return (name, low, high), biggest swing first."""
    base = values(data, "base")
    rows = []
    for name, row in data.items():
        results = [project({**base, name: row[s]})[0] for s in ("worst", "best")]
        if results[0] != results[1]:
            rows.append((name, min(results), max(results)))
    return sorted(rows, key=lambda r: r[2] - r[1], reverse=True)
