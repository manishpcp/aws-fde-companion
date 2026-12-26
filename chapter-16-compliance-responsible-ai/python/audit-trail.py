"""Hash-chained decision trail stored in an S3 Object Lock bucket."""
import hashlib
import json
import re
from datetime import datetime, timezone

LIMIT_INR = 25_000
DECISIONS = {"approved", "rejected", "needs_human"}
PERSONAL = re.compile(r"[^@\s]+@[^@\s]+|\d{10,}")


def check_authority(claim, decision, decided_by):
    """POL-04: limits on what the agent may decide."""
    if decision not in DECISIONS:
        raise ValueError("unknown decision")
    if decided_by != "agent":
        return
    if decision == "rejected":
        raise PermissionError("the agent can never reject")
    if decision == "approved" and claim["amount_inr"] > LIMIT_INR:
        raise PermissionError("amount is above the agent limit")


def digest(record):
    body = {k: v for k, v in record.items() if k != "hash"}
    text = json.dumps(body, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(text.encode()).hexdigest()


def key_for(seq):
    return f"trail/{seq:06d}.json"


def read_trail(s3, bucket):
    """Return the current version of every record, in order."""
    pages = s3.get_paginator("list_objects_v2").paginate(
        Bucket=bucket, Prefix="trail/")
    keys = sorted(o["Key"] for p in pages for o in p.get("Contents", []))
    return [json.loads(s3.get_object(Bucket=bucket, Key=k)["Body"].read())
            for k in keys]


def record_decision(s3, bucket, claim, decision, reason, decided_by, idem_key):
    check_authority(claim, decision, decided_by)
    if PERSONAL.search(reason) or len(reason) > 200:
        raise ValueError("reason looks personal or is too long")
    trail = read_trail(s3, bucket)
    for old in trail:
        if old["idempotency_key"] == idem_key:
            return old
    record = {
        "seq": len(trail) + 1,
        "at": datetime.now(timezone.utc).isoformat(),
        "claim_id": claim["claim_id"],
        "amount_inr": claim["amount_inr"],
        "decision": decision,
        "reason": reason,
        "decided_by": decided_by,
        "idempotency_key": idem_key,
        "prev_hash": trail[-1]["hash"] if trail else "0" * 64,
    }
    record["hash"] = digest(record)
    s3.put_object(Bucket=bucket, Key=key_for(record["seq"]),
                  Body=json.dumps(record).encode(),
                  ContentType="application/json", IfNoneMatch="*")
    return record


def verify(s3, bucket):
    """Return a list of problems. An empty list means the trail is intact."""
    problems = []
    pages = s3.get_paginator("list_object_versions").paginate(
        Bucket=bucket, Prefix="trail/")
    versions = {}
    for page in pages:
        for v in page.get("Versions", []):
            versions[v["Key"]] = versions.get(v["Key"], 0) + 1
        for marker in page.get("DeleteMarkers", []):
            problems.append(f"{marker['Key']}: delete marker")
    problems += [f"{k}: {n} versions" for k, n in versions.items() if n > 1]
    prev = "0" * 64
    for expected, rec in enumerate(read_trail(s3, bucket), start=1):
        if rec["seq"] != expected:
            problems.append(f"record {expected}: sequence gap")
        if rec["prev_hash"] != prev:
            problems.append(f"record {expected}: chain broken")
        if rec["hash"] != digest(rec):
            problems.append(f"record {expected}: content changed")
        prev = rec["hash"]
    return sorted(problems)
