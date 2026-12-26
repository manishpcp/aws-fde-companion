def converse_once(client, request, clock=time.perf_counter):
    started = clock()
    response = client.converse(**request)
    latency_ms = (clock() - started) * 1000
    # Reasoning models also return reasoning blocks; keep only the text.
    text = "".join(b.get("text", "") for b in response["output"]["message"]["content"])
    complete = response["stopReason"] == "end_turn"
    return {
        "decision": parse_decision(text) if complete else None,
        "stop_reason": response["stopReason"],
        "latency_ms": latency_ms,
        "input_tokens": response["usage"]["inputTokens"],
        "output_tokens": response["usage"]["outputTokens"],
    }
