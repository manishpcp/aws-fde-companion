@app.entrypoint
def invoke(payload: dict, context) -> dict:
    prompt = str(payload.get("prompt", "")).strip()
    actor_id = str(payload.get("actor_id", ""))
    session_id = context.session_id
    if not prompt or not session_id or not re.fullmatch(r"[a-z0-9-]{3,64}", actor_id):
        return {"error": "prompt, actor_id and a session ID are required"}

    _instance["id"] = _instance["id"] or uuid.uuid4().hex[:8]
    _instance["calls"] += 1

    client = boto3.client("bedrock-agentcore", region_name=os.environ["APP_REGION"])
    memory_id = os.environ["MEMORY_ID"]
    history = memory.load_history(client, memory_id, actor_id, session_id)
    notes = memory.recall(client, memory_id, actor_id, prompt)
    reply = str(build_agent(history, notes)(prompt)).strip()
    memory.save_turn(client, memory_id, actor_id, session_id, prompt, reply)

    # IDs and counts only: never log prompts or replies (POL-05).
    log.info("session=%s history=%d notes=%d", session_id, len(history), len(notes))
    return {"reply": reply, "instance": _instance["id"],
            "calls_on_instance": _instance["calls"],
            "history_messages": len(history), "preferences_used": len(notes)}
