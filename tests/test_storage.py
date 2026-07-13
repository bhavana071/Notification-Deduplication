import os

from storage import (
    save_notification,
    notification_exists,
    get_timestamp
)


def test_storage():

    key = "sample_key"

    timestamp = "2026-07-13T10:00:00"

    save_notification(key, timestamp)

    assert notification_exists(key)

    assert get_timestamp(key) == timestamp