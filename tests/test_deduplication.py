from deduplication import generate_idempotency_key


def test_same_event_same_user_same_key():
    key1 = generate_idempotency_key("Interview", "101")
    key2 = generate_idempotency_key("Interview", "101")

    assert key1 == key2


def test_different_user():
    key1 = generate_idempotency_key("Interview", "101")
    key2 = generate_idempotency_key("Interview", "102")

    assert key1 != key2


def test_different_event():
    key1 = generate_idempotency_key("Interview", "101")
    key2 = generate_idempotency_key("Assessment", "101")

    assert key1 != key2