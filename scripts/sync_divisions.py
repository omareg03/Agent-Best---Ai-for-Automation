"""Copy the Claude division's department prompts to the Freebuff division.

Freebuff runs the same prompts as Claude. Edit agents/claude-division/, then run:
    python scripts/sync_divisions.py
"""
from __future__ import annotations

import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "agents" / "claude-division"
DST = ROOT / "agents" / "freebuff-division"
DEPARTMENTS = ["social-media", "blog", "it", "silent-evidence", "my-frenchies-n-friends"]


def main() -> int:
    for dept in DEPARTMENTS:
        target = DST / dept
        if target.exists():
            shutil.rmtree(target)
        shutil.copytree(SRC / dept, target)
        print(f"synced {dept}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
