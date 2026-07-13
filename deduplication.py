import hashlib

def generate_idempotency_key(event, user):
    """
    Generate an idempotency key using only event and user.
    Timestamp is intentionally excluded so duplicate
    notifications with different timestamps are detected.
    """
    data = f"{event}:{user}"
    return "sha256:" + hashlib.sha256(data.encode()).hexdigest()