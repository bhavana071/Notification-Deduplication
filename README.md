# Notification Deduplication

## Problem Statement

Duplicate notifications can occur due to retries or race conditions in distributed systems. The objective of this project is to prevent candidates from receiving the same notification multiple times by implementing an idempotency-key mechanism.

The application generates a unique SHA-256 idempotency key using the combination of **Event Name**, **User ID**, and **Timestamp**. Before sending a notification, it checks whether the generated key already exists. If the key is found, the notification is skipped; otherwise, the notification is sent and recorded.

---

## Features

- Generates SHA-256 idempotency keys.
- Prevents duplicate notifications.
- Checks for existing notifications before sending.
- Returns JSON-formatted responses.
- Simple and lightweight Python implementation.

---

## Project Structure

```
Notification-Deduplication/
│
├── notification.py
├── deduplication.py
├── storage.py
├── requirements.txt
├── sample_output.txt
└── README.md
```

---

## Installation Guide

### 1. Clone the Repository

```bash
git clone https://github.com/bhavana071/Notification-Deduplication.git
```

### 2. Navigate to the Project Folder

```bash
cd Notification-Deduplication
```

### 3. Run the Application

```bash
python notification.py
```

**Requirements**

- Python 3.x
- No external libraries are required.

---

## Sample Output

### First Notification

```json
{
    "idempotency_key": "sha256:c984012ec55523e36c9a0a67db49a3f85a826d3eeb286d91871955c2c89e8530",
    "status": "sent",
    "sent_at": "2026-06-18T10:00:00"
}
```

### Duplicate Notification

```json
{
    "idempotency_key": "sha256:c984012ec55523e36c9a0a67db49a3f85a826d3eeb286d91871955c2c89e8530",
    "status": "skipped_duplicate",
    "original_sent_at": "2026-06-18T10:00:00"
}
```

---

## Test Cases

### Test Case 1

**Input**

- Event: Interview
- User ID: 101
- Timestamp: 2026-06-18T10:00:00

**Expected Output**

```
Status: sent
```

---

### Test Case 2

**Input**

- Event: Interview
- User ID: 101
- Timestamp: 2026-06-18T10:00:00

**Expected Output**

```
Status: skipped_duplicate
```

---

### Test Case 3

**Input**

- Event: Interview
- User ID: 102
- Timestamp: 2026-06-18T10:00:00

**Expected Output**

```
Status: sent
```

---

### Test Case 4

**Input**

- Event: Question Engine
- User ID: 102
- Timestamp: 2026-06-18T10:00:00

**Expected Output**

```
Status: sent
```

---

## Repository

GitHub Repository:

**https://github.com/bhavana071/Notification-Deduplication**

---

## Conclusion

This project successfully implements a Notification Deduplication mechanism using SHA-256 idempotency keys. By generating a unique key from the event name, user ID, and timestamp, the application checks for duplicate notifications before sending them. If a duplicate is detected, the notification is skipped, ensuring that users do not receive the same notification multiple times due to retries or race conditions.

The project satisfies the required functionality by implementing idempotency-key logic, checking for duplicates before sending notifications, and returning the specified JSON response format.