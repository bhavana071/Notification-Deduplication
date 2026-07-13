import datetime
from deduplication import generate_idempotency_key
from storage import (
    notification_exists,
    save_notification,
    get_timestamp
)


def process_notification(event, user, timestamp=None):
    """
    Process a notification request.
    Returns a dictionary with the result.
    """

    # Validate Event Name
    if not event.strip():
        return {
            "status": "error",
            "message": "Event Name cannot be empty."
        }

    # Validate User ID
    if not user.strip():
        return {
            "status": "error",
            "message": "User ID cannot be empty."
        }

    # Timestamp Handling
    if timestamp is None or timestamp.strip() == "":
        timestamp = datetime.datetime.now().replace(microsecond=0).isoformat()
    else:
        try:
            datetime.datetime.fromisoformat(timestamp)
        except ValueError:
            return {
                "status": "error",
                "message": "Invalid timestamp. Use ISO 8601 format (YYYY-MM-DDTHH:MM:SS)"
            }

    # Generate Idempotency Key
    # Timestamp is intentionally NOT included
    key = generate_idempotency_key(event, user)

    # Check Duplicate
    if notification_exists(key):
        return {
            "idempotency_key": key,
            "status": "skipped_duplicate",
            "original_sent_at": get_timestamp(key)
        }

    # Save Notification
    save_notification(key, timestamp)

    return {
        "idempotency_key": key,
        "status": "sent",
        "sent_at": timestamp
    }


def main():
    print("===== Notification Deduplication System =====")

    while True:

        event = input("\nEnter Event Name: ").strip()
        user = input("Enter User ID: ").strip()

        timestamp = input(
            "Enter Timestamp (Leave empty for current time): "
        ).strip()

        result = process_notification(event, user, timestamp)

        print()
        print(result)

        choice = input("\nSend another notification? (y/n): ").strip().lower()

        if choice != "y":
            print("\nExiting Notification Deduplication System.")
            break


if __name__ == "__main__":
    main()