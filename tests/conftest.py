import pathlib

import pytest

from shop import rates

QUARANTINE = pathlib.Path(__file__).resolve().parent.parent / "quarantine.txt"


def pytest_collection_modifyitems(config, items):
    if not QUARANTINE.exists():
        return
    names = {line.strip() for line in QUARANTINE.read_text().splitlines()
             if line.strip() and not line.startswith("#")}
    for item in items:
        if item.nodeid in names:
            item.add_marker(pytest.mark.skip(reason="quarantined (see quarantine.txt)"))


@pytest.fixture
def rate_table():
    return rates.load_rates()
