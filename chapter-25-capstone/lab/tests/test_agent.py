import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / os.environ.get("SRC", "solution")))

import agent  # noqa: E402
import handler  # noqa: E402
import rules  # noqa: E402

RETURNS = rules.load("returns", "return_id")


def checks(return_id):
    ret = RETURNS[return_id]
    shipment = rules.load("shipments", "shipment_id")[ret["shipment_id"]]
    claims = list(rules.load("claims", "claim_id").values())
    return rules.violations(ret, shipment, claims)


class FakeBedrock:
    """Always asks to approve, to prove the gate does not trust the model."""

    def __init__(self):
        self.calls = 0

    def converse(self, **kwargs):
        self.calls += 1
        use = {"toolUseId": "t1", "name": "record_decision",
               "input": {"decision": "approved", "reason": "fake"}}
        return {"stopReason": "tool_use", "usage": {},
                "output": {"message": {"role": "assistant",
                                       "content": [{"toolUse": use}]}}}


class FakeTable:
    def __init__(self):
        self.items = {}

    def get_item(self, Key):
        item = self.items.get(Key["return_id"])
        return {"Item": item} if item else {}

    def put_item(self, Item, **kwargs):
        self.items[Item["return_id"]] = Item


def test_eligible_returns_have_no_violations():
    assert checks("MF-RET-000001") == []
    assert checks("MF-RET-000002") == []


def test_each_rule():
    assert "OVER_LIMIT" in checks("MF-RET-000003")
    assert "OUTSIDE_WINDOW" in checks("MF-RET-000004")
    assert "OPEN_CLAIM" in checks("MF-RET-000005")
    assert "NOT_DELIVERED" in checks("MF-RET-000006")
    assert "NOT_OWNER" in checks("MF-RET-000007")
    assert "BAD_AMOUNT" in checks("MF-RET-000010")


def test_model_cannot_override_failed_checks():
    fake = FakeBedrock()
    record = agent.review(RETURNS["MF-RET-000003"], fake, "test-model")
    assert record["decision"] == "needs_human" and fake.calls == 0


def test_gate():
    assert agent.gate("approved", []) == "approved"
    assert agent.gate("approved", ["OVER_LIMIT"]) == "needs_human"
    assert agent.gate("rejected", []) == "needs_human"


def test_replay_does_not_call_model_twice(monkeypatch):
    monkeypatch.setenv("MODEL_ID", "test-model")
    fake, table = FakeBedrock(), FakeTable()
    event = {"return_id": "MF-RET-000001"}
    first = handler.handler(event, None, fake, table)
    second = handler.handler(event, None, fake, table)
    assert first["decision"] == "approved" and second["replayed"]
    assert fake.calls == 1


def test_policy_search():
    ids = [hit["policy_id"] for hit in agent.search_policy("return delivery")]
    assert "RET-01" in ids
