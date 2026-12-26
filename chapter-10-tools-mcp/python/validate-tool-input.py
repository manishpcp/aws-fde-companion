def validate(tool, args):
    if tool not in ARGUMENTS:
        raise ApiError(400, "unknown_tool", "Unknown tool")
    if set(args) != ARGUMENTS[tool]:
        expected = ", ".join(sorted(ARGUMENTS[tool]))
        raise ApiError(400, "bad_arguments", f"Send exactly: {expected}")
    for name, value in args.items():
        if not isinstance(value, str) or not 0 < len(value) <= 500:
            raise ApiError(400, "bad_arguments", f"{name} must be 1 to 500 characters")
        if name in PATTERNS and not re.fullmatch(PATTERNS[name], value):
            raise ApiError(400, "bad_arguments", f"{name} has the wrong format")
    if tool == "record_decision" and args["decision"] not in ("approved", "needs_human"):
        raise ApiError(400, "bad_arguments", "decision is approved or needs_human")
