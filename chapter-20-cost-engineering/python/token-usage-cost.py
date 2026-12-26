FIELDS = {
    "inputTokens": "input",
    "outputTokens": "output",
    "cacheReadInputTokens": "cache_read",
    "cacheWriteInputTokens": "cache_write",
}


def call_cost(usage: dict, price: dict) -> float:
    total = sum(usage.get(field, 0) * price[key] for field, key in FIELDS.items())
    return total / 1_000_000
