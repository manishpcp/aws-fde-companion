FORBIDDEN = {
    "alter", "call", "create", "deallocate", "delete", "describe", "drop",
    "execute", "grant", "insert", "merge", "msck", "optimize", "prepare",
    "revoke", "show", "truncate", "unload", "update", "vacuum",
}


def guard_sql(sql, layer, max_rows=100):
    sql = sql.strip().rstrip(";").strip()
    if any(mark in sql for mark in ('"', "`", "--", "/*", ";")):
        raise UnsafeQuery("comments, quoted names or extra statements")
    bare = re.sub(r"'(?:[^']|'')*'", "''", sql).lower()
    words = re.findall(r"[a-z_][a-z0-9_]*", bare)
    if not words or words[0] not in ("select", "with"):
        raise UnsafeQuery("not a SELECT statement")
    if FORBIDDEN.intersection(words):
        raise UnsafeQuery("forbidden keyword")
    restricted = {
        column
        for table in layer["tables"].values()
        for column, info in table["columns"].items()
        if info.get("restricted")
    }
    if restricted.intersection(words):
        raise UnsafeQuery("restricted column")
    if re.search(r"(\bselect\s+(distinct\s+|all\s+)?|,\s*|\.)\*", bare):
        raise UnsafeQuery("SELECT * is not allowed")
    if re.search(r"\b(from|join)\s+[a-z_]\w*(\s+(as\s+)?[a-z_]\w*)?\s*,", bare):
        raise UnsafeQuery("comma join")
    ctes = set(re.findall(r"(?:\bwith|,)\s*([a-z_]\w*)\s+as\s*\(", bare))
    used = set(re.findall(r"\b(?:from|join)\s+([a-z_][\w.]*)", bare))
    unknown = used - ctes - set(layer["tables"])
    if unknown:
        raise UnsafeQuery(f"unknown table: {', '.join(sorted(unknown))}")
    limit = re.search(r"\blimit\s+(\d+)\s*$", bare)
    if not limit:
        return f"{sql}\nLIMIT {max_rows}"
    if int(limit.group(1)) > max_rows:
        raise UnsafeQuery("LIMIT too high")
    return sql
