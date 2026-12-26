"""Send three return requests to the deployed agent."""
import json
import os

import boto3

FUNCTION = "meridian-dev-ch25-agent"


def invoke(payload: dict) -> dict:
    response = boto3.client(
        "lambda", region_name=os.environ["AWS_REGION"]).invoke(
        FunctionName=FUNCTION, Payload=json.dumps(payload))
    body = json.loads(response["Payload"].read())
    if "FunctionError" in response:
        raise RuntimeError(body)
    return body


if __name__ == "__main__":
    for return_id in ("MF-RET-000001", "MF-RET-000003", "MF-RET-000009"):
        print(json.dumps(invoke({"return_id": return_id}), indent=2))
