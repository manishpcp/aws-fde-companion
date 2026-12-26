def save_turn(client, memory_id: str, actor_id: str, session_id: str,
              user_text: str, reply: str) -> None:
    client.create_event(
        memoryId=memory_id, actorId=actor_id, sessionId=session_id,
        eventTimestamp=datetime.now(timezone.utc),
        payload=[
            {"conversational": {"role": "USER", "content": {"text": user_text}}},
            {"conversational": {"role": "ASSISTANT", "content": {"text": reply}}},
        ],
    )


def recall(client, memory_id: str, actor_id: str, query: str) -> list[str]:
    """Search this actor's long-term preferences, and nobody else's."""
    found = client.retrieve_memory_records(
        memoryId=memory_id,
        namespace=f"/actors/{actor_id}/preferences/",
        searchCriteria={"searchQuery": query, "topK": 3},
    )
    return [r["content"]["text"] for r in found["memoryRecordSummaries"]]
