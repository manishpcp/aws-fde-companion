def rerank_search(query, top_k=3):
    candidates = semantic_search(query, top_k=5)
    if not candidates:
        return []
    region = os.environ["AWS_REGION"]
    model_arn = (
        f"arn:aws:bedrock:{region}::foundation-model/"
        f"{os.environ['RERANK_MODEL_ID']}"
    )
    response = agent_runtime().rerank(
        queries=[{"type": "TEXT", "textQuery": {"text": query}}],
        sources=[
            {
                "type": "INLINE",
                "inlineDocumentSource": {
                    "type": "TEXT",
                    "textDocument": {"text": hit["excerpt"]},
                },
            }
            for hit in candidates
        ],
        rerankingConfiguration={
            "type": "BEDROCK_RERANKING_MODEL",
            "bedrockRerankingConfiguration": {
                "modelConfiguration": {"modelArn": model_arn},
                "numberOfResults": min(top_k, len(candidates)),
            },
        },
    )
    return [candidates[r["index"]] for r in response["results"]]
