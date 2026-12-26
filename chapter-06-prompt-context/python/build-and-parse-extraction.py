def build_request(model_id, system_text, email, use_schema=True):
    safe = email.replace("</email>", "")
    request = {
        "modelId": model_id,
        "system": [{"text": system_text}],
        "messages": [{"role": "user", "content": [
            {"text": f"<email>\n{safe}\n</email>"}]}],
        "inferenceConfig": {"maxTokens": 600, "temperature": 0},
    }
    if use_schema:
        request["outputConfig"] = {"textFormat": {
            "type": "json_schema",
            "structure": {"jsonSchema": {
                "name": "claim_extraction",
                "schema": json.dumps(SCHEMA)}}}}
    return request


def extract(client, request, email):
    """One call and at most one repair. Returns (record or None, errors)."""
    for _ in range(2):
        response = client.converse(**request)
        if response["stopReason"] != "end_turn":
            return None, [f"stopReason: {response['stopReason']}"]
        message = response["output"]["message"]
        text = "".join(b.get("text", "") for b in message["content"])
        try:
            record = json.loads(text)
            errors = validate(record, email)
        except json.JSONDecodeError:
            errors = ["reply was not valid JSON"]
        if not errors:
            return record, []
        request["messages"] += [message, {"role": "user", "content": [
            {"text": "Fix these problems and reply with JSON only: "
                     + "; ".join(errors)}]}]
    return None, errors
