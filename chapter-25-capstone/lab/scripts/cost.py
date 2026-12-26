"""Monthly model cost from measured tokens. You supply today's prices."""
import argparse
import json
from pathlib import Path


def monthly_cost(summary, returns, price_in, price_out) -> float:
    per_case_in = summary["input_tokens"] / summary["cases"]
    per_case_out = summary["output_tokens"] / summary["cases"]
    return returns * (per_case_in * price_in + per_case_out * price_out) / 1e6


if __name__ == "__main__":
    args = argparse.ArgumentParser()
    args.add_argument("--returns", type=int, required=True, help="per month")
    args.add_argument("--price-in", type=float, required=True,
                      help="USD per million input tokens")
    args.add_argument("--price-out", type=float, required=True,
                      help="USD per million output tokens")
    a = args.parse_args()
    report = Path(__file__).resolve().parents[1] / "eval-report.json"
    summary = json.loads(report.read_text())["summary"]
    cost = monthly_cost(summary, a.returns, a.price_in, a.price_out)
    print(f"Model cost per month: USD {cost:.2f}")
