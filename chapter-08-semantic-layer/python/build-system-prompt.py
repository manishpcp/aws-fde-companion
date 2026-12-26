def build_system_prompt(layer):
    lines = [
        "You write one Amazon Athena SQL SELECT statement.",
        "Return only SQL. No comments, quoted identifiers or SELECT *.",
        "Use only the tables, columns and joins listed here.",
        "If they cannot answer the question, return CANNOT_ANSWER.",
        "",
        "Tables:",
    ]
    for table, meta in layer["tables"].items():
        lines.append(f"- {table}: {meta['description']}")
        for column, info in meta["columns"].items():
            if not info.get("restricted"):
                lines.append(
                    f"    {column} ({info['type']}): {info['description']}")
    lines.append("Joins:")
    lines += [f"- {join}" for join in layer["joins"]]
    lines.append("Metrics:")
    lines += [f"- {name} = {expr}" for name, expr in layer["metrics"].items()]
    return "\n".join(lines)
