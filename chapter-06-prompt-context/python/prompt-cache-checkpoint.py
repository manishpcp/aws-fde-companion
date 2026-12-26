response = client.converse(
    modelId=os.environ["CACHE_MODEL_ID"],
    system=[{"text": system},
            {"cachePoint": {"type": "default"}}],
    messages=[{"role": "user", "content": [
        {"text": f"<email>\n{item['body']}\n</email>"}]}],
    inferenceConfig={"maxTokens": 2000})
