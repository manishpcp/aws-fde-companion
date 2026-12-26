def build_phases(gaps):
    """Split the ordered gaps into three 30-day phases."""
    size = math.ceil(len(gaps) / len(PHASES))
    return [gaps[i * size:(i + 1) * size] for i in range(len(PHASES))]
