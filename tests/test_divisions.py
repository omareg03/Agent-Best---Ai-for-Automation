"""The Freebuff division runs exactly the Claude division's prompts."""
from __future__ import annotations

from pathlib import Path

from scripts import sync_divisions

ROOT = Path(__file__).resolve().parents[1]


def _files(base: Path) -> dict[str, bytes]:
    return {str(p.relative_to(base)): p.read_bytes() for p in sorted(base.rglob("*")) if p.is_file()}


def test_divisions_have_the_same_prompts():
    for dept in sync_divisions.DEPARTMENTS:
        claude = _files(sync_divisions.SRC / dept)
        freebuff = _files(sync_divisions.DST / dept)
        assert claude, f"no prompts in claude-division/{dept}"
        assert claude == freebuff, f"{dept}: run python scripts/sync_divisions.py"
