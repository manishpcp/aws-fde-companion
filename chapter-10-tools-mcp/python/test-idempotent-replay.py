def test_retry_is_replayed_even_if_reason_changes():
    api = make_api()
    assert decide(api, 1)["replayed"] is False
    assert decide(api, 1, reason="Reworded.")["replayed"] is True
    assert decide(api, 1, "needs_human")["error"]["code"] == "key_reused"
