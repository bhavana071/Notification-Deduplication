# Notification Deduplication

## Problem Statement

Duplicate notifications can occur due to retries, network failures, or repeated notification requests in distributed systems. The objective of this project is to prevent users from receiving the same notification multiple times by implementing an idempotency-key mechanism.

Unlike the previous implementation, the idempotency key is now generated using only the **Event Name** and **User ID**, ensuring that duplicate notifications are detected even if they arrive with different timestamps.

---

# Features

- Generates SHA-256 idempotency keys.
- Idempotency key is based on **Event Name + User ID**.
- Prevents duplicate notifications.
- Stores notification history persistently using a JSON file.
- Automatically expires old notification records after **24 hours (TTL)**.
- Validates timestamps using ISO 8601 format.
- Returns JSON-formatted responses.
- Basic input validation for Event Name and User ID.
- Includes automated unit tests using **pytest**.

---

# Project Structure

```
Notification-Deduplication/
│
├── notification.py
├── deduplication.py
├── storage.py
├── notifications.json
├── requirements.txt
├── sample_output.txt
├── README.md
├── .gitignore
│
└── tests/
    ├── test_deduplication.py
    └── test_storage.py
```

---

# Workflow

```
Notification Request
        │
        ▼
Generate SHA-256 Idempotency Key
(Event Name + User ID)
        │
        ▼
Check Existing Notification
        │
   ┌────┴────┐
   │         │
Exists     Not Exists
   │         │
Skip      Save Notification
   │         │
   └────┬────┘
        ▼
Return JSON Response
```

---

# Installation

## Clone the Repository

```bash
git clone https://github.com/bhavana071/Notification-Deduplication.git
```

## Navigate to the Project

```bash
cd Notification-Deduplication
```

## Install Requirements

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
python notification.py
```

---

# Requirements

- Python 3.10 or above
- pytest

---

# Sample Output

## First Notification

```json
{
    "idempotency_key": "sha256:xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
    "status": "sent",
    "sent_at": "2026-07-13T10:00:00"
}
```

## Duplicate Notification

Although the second request has a different timestamp, it is identified as a duplicate because the idempotency key depends only on the Event Name and User ID.

```json
{
    "idempotency_key": "sha256:xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx",
    "status": "skipped_duplicate",
    "original_sent_at": "2026-07-13T10:00:00"
}
```

---

# Functional Test Cases

## Test Case 1

**Input**

- Event: Interview
- User ID: 101
- Timestamp: Current Time

**Expected Output**

```
Status: sent
```

---

## Test Case 2

**Input**

- Event: Interview
- User ID: 101
- Timestamp: Different Current Time

**Expected Output**

```
Status: skipped_duplicate
```

---

## Test Case 3

**Input**

- Event: Interview
- User ID: 102

**Expected Output**

```
Status: sent
```

---

## Test Case 4

**Input**

- Event: Assessment
- User ID: 101

**Expected Output**

```
Status: sent
```

---

## Test Case 5

**Input**

Empty Event Name

**Expected Output**

```
Error: Event Name cannot be empty.
```

---

## Test Case 6

**Input**

Empty User ID

**Expected Output**

```
Error: User ID cannot be empty.
```

---

## Test Case 7

**Input**

```
Timestamp: invalid-date
```

**Expected Output**

```
Error: Invalid timestamp.
Use ISO 8601 format.
```

---

# Challenges

| Challenge | Solution |
|-----------|----------|
| Duplicate detection failed due to changing timestamps | Removed timestamp from idempotency key generation. |
| Notification history lost after restart | Implemented persistent JSON storage. |
| Unlimited storage growth | Added 24-hour TTL cleanup. |
| Invalid timestamp input | Added ISO 8601 validation. |
| No automated testing | Added pytest-based unit tests. |

---

# Performance

- SHA-256 key generation is lightweight and efficient.
- JSON storage is suitable for small-scale applications.
- Duplicate lookup is performed before every notification.
- Expired notification entries are automatically removed.

---

# Improvements Over Previous Version

- Persistent storage across application restarts.
- TTL-based cleanup of old notification records.
- Realistic duplicate detection using Event Name and User ID.
- Timestamp validation.
- Reusable `process_notification()` function.
- Automated regression tests using pytest.

---

# Limitations

- JSON storage is suitable only for small-scale projects.
- For large-scale production deployments, Redis or another distributed cache is recommended.

---

# Future Enhancements

- Redis-based storage backend.
- Configurable TTL.
- SQLite database support.
- REST API integration.
- Multi-user concurrent notification processing.

---

# Repository

GitHub Repository:

https://github.com/bhavana071/Notification-Deduplication

---

# Conclusion

This project implements a reliable Notification Deduplication system using SHA-256 idempotency keys generated from the **Event Name** and **User ID**. Persistent JSON storage ensures notification history survives application restarts, while TTL-based expiration prevents unbounded storage growth. Timestamp validation improves input reliability, and automated unit tests help prevent regressions.

The project now provides a more realistic and production-oriented implementation of notification deduplication compared to the initial version.