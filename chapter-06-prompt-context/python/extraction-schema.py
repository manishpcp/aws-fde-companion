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


# Supported lab format: an explicit request followed by INR, Rs, or the rupee sign.
INR_AMOUNT = r"(?:INR\b|Rs\.?(?![A-Za-z])|\u20b9)\s*([0-9]+(?:,[0-9]{3})*)(?![\d,]|\.\d)"
CLAIMED_AMOUNT = re.compile(
    r"\b(?:reimburse|claim|refund|compensation)\b\s*"
    r"(?:(?:of|for)\s+|:\s*)?" + INR_AMOUNT,
    re.IGNORECASE,
)
ANY_INR_AMOUNT = re.compile(INR_AMOUNT, re.IGNORECASE)
FOREIGN_CURRENCY = re.compile(r"[$\u20ac\u00a3]|\b(?:USD|EUR|GBP)\b", re.IGNORECASE)
CONTACT_DETAILS = re.compile(
    r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}|\+?\d(?:[\s().-]*\d){9,14}"
)


def validate(record, email):
    """Return review reasons for malformed or unsupported extractions."""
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
    if amount is not None:
        claimed = CLAIMED_AMOUNT.findall(email)
        mentions = ANY_INR_AMOUNT.findall(email)
        # The teaching parser refers all multiple-amount and mixed-currency emails.
        if (amount <= 0 or len(claimed) != 1 or len(mentions) != 1
                or FOREIGN_CURRENCY.search(email)
                or amount != int(claimed[0].replace(",", ""))):
            errors.append("amount_inr needs one matching explicit INR claim amount")

    if CONTACT_DETAILS.search(record["description"]):
        errors.append("description contains possible contact details")

    absent = {name for name in ("shipment_id", "amount_inr")
              if record[name] is None}
    if record["claim_type"] == "unclear":
        absent.add("claim_type")
    if set(record["missing_information"]) != absent:
        errors.append(f"missing_information must be exactly {sorted(absent)}")
    return errors
