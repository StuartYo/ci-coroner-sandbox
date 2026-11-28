"""Due-date labels for the demo shop's invoices."""
import os
from datetime import timezone

try:
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    ZoneInfo = None


def local_zone():
    """The zone named by the TZ environment variable (UTC when unset).

    Read through zoneinfo instead of time.tzset so it behaves the same on
    Windows, where tzset does not exist."""
    name = os.environ.get("TZ")
    if not name or ZoneInfo is None:
        return timezone.utc
    try:
        return ZoneInfo(name)
    except Exception:
        return timezone.utc


def due_label(deadline_utc):
    """Calendar date shown on the invoice for a deadline given in UTC."""
    return deadline_utc.astimezone(local_zone()).date().isoformat()
