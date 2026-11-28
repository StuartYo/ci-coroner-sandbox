"""Tax rates for the demo shop."""
import json
import os
import pathlib

DEFAULT_RATES = {"TW": 0.05, "JP": 0.10, "US": 0.0}

_FAILURES = {
    "connection": lambda src: ConnectionError(
        "HTTPSConnectionPool(host='rates-mirror.internal', port=443): Max retries exceeded"),
    "timeout": lambda src: TimeoutError("read timed out after 30s fetching rates mirror"),
    "dns": lambda src: OSError("[Errno -3] Temporary failure in name resolution: 'rates-mirror.internal'"),
}


def load_rates():
    src = os.environ.get("SHOP_RATES_MIRROR")
    if not src:
        return dict(DEFAULT_RATES)
    path = pathlib.Path(src)
    if not path.exists():
        mode = os.environ.get("SHOP_MIRROR_FAILMODE", "connection")
        raise _FAILURES.get(mode, _FAILURES["connection"])(src)
    return json.loads(path.read_text())


def tax_rate(region):
    return load_rates()[region]
