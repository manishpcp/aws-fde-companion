def check_model(client, model_id: str) -> Result:
    response = client.converse(
        modelId=model_id,
        messages=[{"role": "user", "content": [{"text": "Reply with the word ready."}]}],
        inferenceConfig={"maxTokens": 50},
    )
    tokens = response["usage"]["totalTokens"]
    return Result("model", True, f"model answered, {tokens} tokens used")
