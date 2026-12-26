def gate(proposed: str, failed: list[str]) -> str:
    """The authority limit lives here, outside the model."""
    if proposed == "approved" and not failed:
        return "approved"
    return "needs_human"
