def store(detail: dict, s3, table) -> str:
    obj = s3.get_object(Bucket=os.environ["BUCKET_NAME"], Key=detail["canonical_key"])
    claim = json.loads(obj["Body"].read())
    item = {**claim, "fingerprint": detail["fingerprint"]}
    try:
        table.put_item(Item=item, ConditionExpression="attribute_not_exists(claim_id)")
        return "stored"
    except ClientError as exc:
        if exc.response["Error"]["Code"] != "ConditionalCheckFailedException":
            raise
    existing = table.get_item(
        Key={"claim_id": claim["claim_id"]}, ConsistentRead=True
    )["Item"]
    if existing["fingerprint"] == detail["fingerprint"]:
        return "duplicate"
    raise Conflict(claim["claim_id"])
