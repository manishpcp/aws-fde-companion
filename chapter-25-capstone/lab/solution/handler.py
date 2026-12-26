"""Lambda entry point: {"return_id": "MF-RET-000001", "dry_run": false}."""
import json
import os
import time

import boto3
from botocore.config import Config
from botocore.exceptions import ClientError

import agent
import rules


def handler(event, context, client=None, table=None):
    started = time.time()
    ret = rules.load("returns", "return_id").get(event.get("return_id"))
    if ret is None:
        return {"statusCode": 404, "error": "unknown return_id"}
    ret = {k: v for k, v in ret.items() if k != "expected"}
    dry_run = bool(event.get("dry_run"))
    if not dry_run:
        table = table or boto3.resource("dynamodb").Table(os.environ["TABLE_NAME"])
        key = {"return_id": ret["return_id"]}
        saved = table.get_item(Key=key, ConsistentRead=True).get("Item")
        if saved:
            return {"statusCode": 200, "replayed": True,
                    **json.loads(saved["record"])}
    client = client or boto3.client(
        "bedrock-runtime",
        config=Config(retries={"mode": "adaptive", "max_attempts": 5}))
    guardrail = None
    if os.environ.get("GUARDRAIL_ID"):
        guardrail = {"id": os.environ["GUARDRAIL_ID"],
                     "version": os.environ["GUARDRAIL_VERSION"]}
    record = agent.review(ret, client, os.environ["MODEL_ID"], guardrail)
    if not dry_run:
        try:
            table.put_item(
                Item={"return_id": ret["return_id"], "record": json.dumps(record)},
                ConditionExpression="attribute_not_exists(return_id)")
        except ClientError as exc:
            if exc.response["Error"]["Code"] != "ConditionalCheckFailedException":
                raise
            saved = table.get_item(Key=key, ConsistentRead=True).get("Item")
            if not saved:
                raise
            return {"statusCode": 200, "replayed": True, **json.loads(saved["record"])}
    print(json.dumps({"return_id": record["return_id"],
                      "decision": record["decision"],
                      "checks_failed": record["checks_failed"],
                      "usage": record["usage"],
                      "ms": int((time.time() - started) * 1000)}))
    return {"statusCode": 200, "replayed": False, **record}
