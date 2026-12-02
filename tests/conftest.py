import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))


def pytest_bdd_apply_tag(tag, function):
    """Ketryx trace tags (@id:..., @tests:...) are metadata for Ketryx, not pytest markers."""
    if ":" in tag:
        return True
    return None
