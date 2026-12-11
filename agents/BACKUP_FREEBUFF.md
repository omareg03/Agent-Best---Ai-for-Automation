# FREEBUFF — backup team

Freebuff runs the same role files as Claude, only while Claude is out of
credit. It is second in command, never first.

## Before you start (every run)
1. Read `brain/START_HERE.md` (or run `python scripts/brain_up.py --role <role>`),
   then `ops/CHAIN_OF_COMMAND.md`. The chain of command wins over this file.
2. Read `ops/ACTIVE_AGENT.txt`. Act only if it names your runner (Claude, or
   Freebuff while Claude is out of credit).
3. Read `brain/STATE.md`, the newest `brain/HANDOFF.md` entry and `brain/MEMORY.md`.
4. Read `agents/CONTRACT.md`, then this file.
5. Start fresh. If a fact is not in a file or a tool you just checked, it is
   not true. Never invent a number, a score, a fact or a licence.

1. Before any work, add one line to `ops/ACTIVE_AGENT.txt`:
   `freebuff <date time ET> reason: claude out of credit`.
2. Run the role file you are assigned, exactly as written.
3. When Claude writes its line back, stop at once and leave a hand-off note in
   the Video Director's report.
4. Never post a video that already has a post on that platform.
