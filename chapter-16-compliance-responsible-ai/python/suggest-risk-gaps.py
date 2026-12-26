def main():
    register = json.loads(Path("data/risk_register.json").read_text())
    titles = "\n".join(r["risk"] for r in register)
    reply = boto3.client("bedrock-runtime").converse(
        modelId=os.environ["MODEL_ID"],
        system=[{"text": SYSTEM}],
        messages=[{"role": "user", "content": [{"text": titles}]}],
        inferenceConfig={"maxTokens": 800})
    text = "".join(b.get("text", "")
                   for b in reply["output"]["message"]["content"])
    Path("build").mkdir(exist_ok=True)
    Path("build/suggestions.md").write_text("DRAFT, unreviewed\n\n" + text)
    print(text)
