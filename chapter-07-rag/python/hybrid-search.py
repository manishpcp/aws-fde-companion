def hybrid_search(query, top_k=3):
    docs = load_policies()
    vector_ids = [hit["policy_id"] for hit in semantic_search(query, top_k=5)]
    keyword_ids = bm25_rank(query, docs)[:5]
    fused = rrf([vector_ids, keyword_ids])
    return [hit_for(policy_id, docs) for policy_id in fused[:top_k]]
