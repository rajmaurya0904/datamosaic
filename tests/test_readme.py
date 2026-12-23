"""README sanity checks: title, opening line, and problem statement."""

from pathlib import Path


def test_readme_has_title_opening_and_problem() -> None:
    text = Path("README.md").read_text(encoding="utf-8")
    assert text.startswith("# DataMosaic")
    assert "merges heterogeneous CSV/JSON sources" in text
    assert "The problem:" in text
    assert "messy" in text