"""Deterministic checks. The model never decides eligibility or authority."""
import json
from datetime import date
from pathlib import Path

LIMIT_INR = 25_000
WINDOW_DAYS = 7
OPEN_STATUSES = {"received", "triaged", "under_review"}


def data_dir() -> Path:
    here = Path(__file__).resolve().parent
    return here / "data" if (here / "data").is_dir() else here.parent / "data"


def load(name: str, key: str) -> dict:
    lines = (data_dir() / f"{name}.jsonl").read_text().splitlines()
    return {row[key]: row for row in map(json.loads, filter(None, lines))}


def violations(ret: dict, shipment: dict | None, claims: list[dict]) -> list[str]:
    """Return the codes that stop the agent approving. Empty means eligible."""
    if shipment is None:
        return ["NO_SHIPMENT"]
    found = []
    # TODO 1: add NOT_OWNER, NOT_DELIVERED, OUTSIDE_WINDOW, BAD_AMOUNT,
    # OVER_LIMIT and OPEN_CLAIM using data/policies/RET-01.md.
    return found
