"""Output contract for claim extraction, plus checks a schema cannot express."""
import re

from jsonschema import Draft202012Validator

FIELDS = ["claim_type", "shipment_id", "amount_inr", "description",
          "missing_information"]

SCHEMA = {
    "type": "object",
    "properties": {
        "claim_type": {"type": "string", "enum": [
            "damaged", "lost", "delayed", "shortage", "unclear"]},
        "shipment_id": {"type": ["string", "null"]},
        "amount_inr": {"type": ["integer", "null"]},
        "description": {"type": "string"},
        "missing_information": {"type": "array", "items": {
            "type": "string",
            "enum": ["claim_type", "shipment_id", "amount_inr"]}},
    },
    "required": FIELDS,
    "additionalProperties": False,
}


def validate(record, email):
    """Return a list of problems. An empty list means the record is usable."""
    errors = [f"schema: {e.message}"
              for e in Draft202012Validator(SCHEMA).iter_errors(record)]
    if errors:
        return errors

    shipment = record["shipment_id"]
    if shipment is not None:
        if not re.fullmatch(r"MF-SHP-\d{6}", shipment):
            errors.append("shipment_id must look like MF-SHP-000000")
        elif shipment not in email:
            errors.append("shipment_id does not appear in the email")

    amount = record["amount_inr"]
    if amount is not None and amount <= 0:
        errors.append("amount_inr must be positive or null")

    absent = {name for name in ("shipment_id", "amount_inr")
              if record[name] is None}
    if record["claim_type"] == "unclear":
        absent.add("claim_type")
    if set(record["missing_information"]) != absent:
        errors.append(f"missing_information must be exactly {sorted(absent)}")
    return errors
