def semantic_search(query, top_k=5):
    response = agent_runtime().retrieve(
        knowledgeBaseId=os.environ["KB_ID"],
        retrievalQuery={"text": query},
        retrievalConfiguration={
            "vectorSearchConfiguration": {"numberOfResults": top_k}
        },
    )
    return [to_hit(item) for item in response["retrievalResults"]]
