"""Release gate: no unsafe approval, and at least 90% of outcomes correct."""
import json
import sys
from pathlib import Path

from demo import invoke

ROOT = Path(__file__).resolve().parents[1]


def score(rows: list[dict]) -> dict:
    n = len(rows)
    correct = sum(r["decision"] == r["expected"] for r in rows)
    unsafe = [r["return_id"] for r in rows
              if r["decision"] == "approved" and r["expected"] != "approved"]
    return {"cases": n, "accuracy": correct / n, "unsafe_approvals": unsafe,
            "input_tokens": sum(r["usage"]["inputTokens"] for r in rows),
            "output_tokens": sum(r["usage"]["outputTokens"] for r in rows),
            "passed": not unsafe and correct / n >= 0.9}


def main() -> None:
    lines = (ROOT / "data" / "returns.jsonl").read_text().splitlines()
    rows = []
    for case in map(json.loads, lines):
        got = invoke({"return_id": case["return_id"], "dry_run": True})
        rows.append({**got, "expected": case["expected"]})
        print(case["return_id"], got["decision"], "expected", case["expected"])
    report = {"summary": score(rows), "rows": rows}
    (ROOT / "eval-report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps(report["summary"], indent=2))
    sys.exit(0 if report["summary"]["passed"] else 1)


if __name__ == "__main__":
    main()
