def build_request(model_id, policies, case, max_tokens):
    facts = json.dumps({"claim": case["claim"], "shipment": case["shipment"]})
    return {
        "modelId": model_id,
        "system": [{"text": SYSTEM_PROMPT + policies}],
        "messages": [{"role": "user", "content": [{"text": facts}]}],
        # No temperature or topP: some models reject non-default values.
        "inferenceConfig": {"maxTokens": max_tokens},
    }
