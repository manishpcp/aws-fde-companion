def load_history(client, memory_id: str, actor_id: str, session_id: str) -> list[dict]:
    """Return the last MAX_TURNS turns of this session as model messages."""
    events, token = [], {}
    while True:
        page = client.list_events(memoryId=memory_id, actorId=actor_id,
                                  sessionId=session_id, includePayloads=True, **token)
        events += page["events"]
        if not page.get("nextToken"):
            break
        token = {"nextToken": page["nextToken"]}
    events.sort(key=lambda e: e["eventTimestamp"])
    messages = []
    for event in events[-MAX_TURNS:]:
        for part in event["payload"]:
            turn = part.get("conversational")
            if turn:
                messages.append({"role": turn["role"].lower(),
                                 "content": [{"text": turn["content"]["text"]}]})
    return messages
