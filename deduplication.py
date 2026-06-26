import hashlib

def generate_idempotency_key(event, user, timestamp):
    data = f"{event}:{user}:{timestamp}"
    return "sha256:" + hashlib.sha256(data.encode()).hexdigest()