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
    if shipment["customer_id"] != ret["customer_id"]:
        found.append("NOT_OWNER")
    if shipment["delivered_at"] is None:
        found.append("NOT_DELIVERED")
    else:
        delivered = date.fromisoformat(shipment["delivered_at"])
        age = (date.fromisoformat(ret["requested_at"]) - delivered).days
        if not 0 <= age <= WINDOW_DAYS:
            found.append("OUTSIDE_WINDOW")
    if not 0 < ret["amount_inr"] <= shipment["declared_value_inr"]:
        found.append("BAD_AMOUNT")
    if ret["amount_inr"] > LIMIT_INR:
        found.append("OVER_LIMIT")
    if any(c["shipment_id"] == ret["shipment_id"] and c["status"] in OPEN_STATUSES
           for c in claims):
        found.append("OPEN_CLAIM")
    return found
