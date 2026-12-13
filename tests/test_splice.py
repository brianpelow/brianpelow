"""Tests for the README splice. No network: fetch is never called."""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location(
    "splice_readme", Path(__file__).resolve().parent.parent / "scripts" / "splice_readme.py"
)
splice_readme = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(splice_readme)

DOC = "intro\n<!-- CATALOG:START -->\nold\n  <!-- CATALOG:END -->\noutro\n"


def test_replaces_only_the_marked_region() -> None:
    out = splice_readme.splice(DOC, "CATALOG", "new block")
    assert out == "intro\n<!-- CATALOG:START -->\nnew block\n  <!-- CATALOG:END -->\noutro\n"


def test_splicing_twice_is_stable() -> None:
    once = splice_readme.splice(DOC, "CATALOG", "new block")
    assert splice_readme.splice(once, "CATALOG", "new block") == once


def test_missing_markers_abort_instead_of_writing() -> None:
    with pytest.raises(SystemExit):
        splice_readme.splice("no markers here", "CATALOG", "block")


def test_readme_carries_the_markers() -> None:
    readme = (Path(__file__).resolve().parent.parent / "README.md").read_text(encoding="utf-8")
    assert "<!-- CATALOG:START -->" in readme and "<!-- CATALOG:END -->" in readme


def test_failed_fetch_aborts_before_any_write(monkeypatch, tmp_path) -> None:
    (tmp_path / "README.md").write_text(DOC, encoding="utf-8")
    monkeypatch.chdir(tmp_path)

    def boom(name: str) -> str:
        raise SystemExit("FAIL: fetch")

    monkeypatch.setattr(splice_readme, "fetch", boom)
    with pytest.raises(SystemExit):
        splice_readme.main()
    assert (tmp_path / "README.md").read_text(encoding="utf-8") == DOC


def test_non_ascii_block_is_rejected(monkeypatch, tmp_path) -> None:
    (tmp_path / "README.md").write_text(DOC, encoding="utf-8")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(splice_readme, "fetch", lambda name: "café")
    with pytest.raises(SystemExit):
        splice_readme.main()
    assert (tmp_path / "README.md").read_text(encoding="utf-8") == DOC
