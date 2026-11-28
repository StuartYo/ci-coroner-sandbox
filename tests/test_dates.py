from datetime import datetime, timezone

from shop.dates import due_label


def test_due_label_for_utc_deadline():
    # Written on a machine that runs in UTC: the label is expected to be the UTC date.
    assert due_label(datetime(2026, 11, 30, 15, 0, tzinfo=timezone.utc)) == "2026-11-30"
