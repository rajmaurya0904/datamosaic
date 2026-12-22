"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import datamosaic


def test_version_is_set() -> None:
    assert datamosaic.__version__
