def effective_level(level, evidence):
    """A claim of 3 or 4 without evidence counts as 2."""
    return level if evidence else min(level, 2)
