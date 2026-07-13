import json
import os
import datetime

STORAGE_FILE = "notifications.json"

# Default TTL = 24 hours
TTL_HOURS = 24


def load_notifications():
    if not os.path.exists(STORAGE_FILE):
        with open(STORAGE_FILE, "w") as f:
            json.dump({}, f)

    with open(STORAGE_FILE, "r") as f:
        return json.load(f)


def save_all_notifications(data):
    with open(STORAGE_FILE, "w") as f:
        json.dump(data, f, indent=4)


def cleanup_expired():
    notifications = load_notifications()

    current_time = datetime.datetime.now()

    expired = []

    for key, value in notifications.items():

        stored_time = datetime.datetime.fromisoformat(value)

        hours = (current_time - stored_time).total_seconds() / 3600

        if hours > TTL_HOURS:
            expired.append(key)

    for key in expired:
        del notifications[key]

    save_all_notifications(notifications)


def save_notification(key, timestamp):

    cleanup_expired()

    notifications = load_notifications()

    notifications[key] = timestamp

    save_all_notifications(notifications)


def notification_exists(key):

    cleanup_expired()

    notifications = load_notifications()

    return key in notifications


def get_timestamp(key):

    notifications = load_notifications()

    return notifications.get(key)