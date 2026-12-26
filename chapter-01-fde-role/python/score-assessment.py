def score(skills, ratings):
    """Return the skills with a gap, highest priority first."""
    gaps = []
    for skill in skills:
        level = effective_level(*ratings[skill["id"]])
        gap = max(skill["target"] - level, 0)
        if gap:
            priority = gap * skill["weight"]
            gaps.append({**skill, "level": level, "gap": gap, "priority": priority})
    return sorted(gaps, key=lambda item: (-item["priority"], item["id"]))
