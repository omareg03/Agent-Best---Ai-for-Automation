"""Brain up: print the start briefing every agent reads before work.

Read-only. Standard library only. Run from anywhere:

    python scripts/brain_up.py                 # briefing
    python scripts/brain_up.py --role uploader # briefing + role file
    python scripts/brain_up.py --list          # roles and their files
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BRAIN = ROOT / "brain"
ROLES = BRAIN / "roles"
CHAIN = ROOT / "ops" / "CHAIN_OF_COMMAND.md"
ACTIVE = ROOT / "ops" / "ACTIVE_AGENT.txt"
STATE = BRAIN / "STATE.md"
HANDOFF = BRAIN / "HANDOFF.md"

READ_ORDER = [
    "brain/START_HERE.md",
    "AGENTS.md",
    "ops/CHAIN_OF_COMMAND.md",
    "ops/ACTIVE_AGENT.txt",
    "brain/STATE.md",
    "brain/roles/<your role>.md",
    "brain/HANDOFF.md (newest entry)",
]


def roles() -> dict[str, Path]:
    return {p.stem: p for p in sorted(ROLES.glob("*.md"))}


def active_agent() -> str:
    if not ACTIVE.exists():
        return "MISSING: ops/ACTIVE_AGENT.txt (stop and ask Omar)"
    lines = [ln.strip() for ln in ACTIVE.read_text(encoding="utf-8").splitlines() if ln.strip()]
    return lines[-1] if lines else "EMPTY: ops/ACTIVE_AGENT.txt (stop and ask Omar)"


def todays_slots(today: dt.date) -> str:
    if not CHAIN.exists():
        return "MISSING: ops/CHAIN_OF_COMMAND.md"
    day = today.strftime("%A")
    slots = []
    for line in CHAIN.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 3 and cells[0] == day:
            if len(cells) >= 6:  # Day | Slot | YouTube | Instagram | TikTok | Facebook
                slots.append(f"{cells[1]}: YouTube {cells[2]}, Instagram {cells[3]}, TikTok {cells[4]}, Facebook {cells[5]}")
            else:  # Day | Morning | Evening | Night
                slots.append(", ".join(cells[1:]))
    if slots:
        return "\n  " + "\n  ".join(slots)
    return f"No slot row for {day} in ops/CHAIN_OF_COMMAND.md"


def open_tasks() -> list[str]:
    if not STATE.exists():
        return ["MISSING: brain/STATE.md"]
    out = []
    for line in STATE.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 7 and re.match(r"^[A-Z]+-\d+$", cells[0]):
            task_id, task, owner, status, nxt = cells[:5]
            if status not in ("done", "dropped"):
                out.append(f"{task_id} [{status}] {owner}: {nxt}")
    return out or ["none open"]


def last_handoff() -> str:
    if not HANDOFF.exists():
        return "MISSING: brain/HANDOFF.md"
    for line in HANDOFF.read_text(encoding="utf-8").splitlines():
        if line.startswith("### H-") and "___" not in line:
            return line[4:]
    return "none yet"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--role", help="print this role file too (see --list)")
    ap.add_argument("--list", action="store_true", help="list the roles and exit")
    args = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    found = roles()

    if args.list:
        for name, path in found.items():
            print(f"{name:12} {path.relative_to(ROOT).as_posix()}")
        return 0
    if args.role and args.role not in found:
        print(f"Unknown role '{args.role}'. Roles: {', '.join(found)}", file=sys.stderr)
        return 2

    print("=== A.R.T. BRAIN UP ===")
    print("Read in this order:")
    for i, f in enumerate(READ_ORDER, 1):
        print(f"  {i}. {f}")
    print(f"\nActive agent (only this one may touch Metricool): {active_agent()}")
    print(f"Today's slots: {todays_slots(dt.date.today())}")
    print("\nOpen tasks (brain/STATE.md):")
    for t in open_tasks():
        print(f"  - {t}")
    print(f"\nNewest handoff: {last_handoff()}")
    print("\nGates: ask Omar before send, post, pay, delete, merge to main, or a rule change (AGENTS.md).")
    if args.role:
        print(f"\n=== ROLE: {args.role} ===\n")
        print(found[args.role].read_text(encoding="utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
