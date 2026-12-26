import json
import os
from hashlib import sha256

from botocore.exceptions import ClientError


def store(detail: dict, s3, table) -> str:
    request = {"Bucket": os.environ["BUCKET_NAME"], "Key": detail["canonical_key"]}
    if version_id := detail.get("canonical_version_id"):
        request["VersionId"] = version_id
    obj = s3.get_object(**request)
    with obj["Body"] as body:
        canonical = body.read()
    fingerprint = sha256(canonical).hexdigest()
    claim = json.loads(canonical)
    if fingerprint != detail["fingerprint"] or claim["claim_id"] != detail["claim_id"]:
        raise Conflict(detail["claim_id"])
    item = {**claim, "fingerprint": fingerprint}
    try:
        table.put_item(Item=item, ConditionExpression="attribute_not_exists(claim_id)")
        return "stored"
    except ClientError as exc:
        if exc.response["Error"]["Code"] != "ConditionalCheckFailedException":
            raise
    existing = table.get_item(
        Key={"claim_id": claim["claim_id"]}, ConsistentRead=True
    ).get("Item")
    if existing and existing["fingerprint"] == fingerprint:
        return "duplicate"
    raise Conflict(claim["claim_id"])
