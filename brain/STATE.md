# STATE — the live board

Last updated: 2026-12-11 by Claude.

This file is the only place that says what is happening now. If it disagrees with a chat message, this file wins.
It holds one row per task and nothing else. Detail goes in `HANDOFF.md`.

## Status values

| Value | Means |
|---|---|
| `todo` | Claimed and not started |
| `in_progress` | Someone is working on it now |
| `blocked` | Cannot continue. The blocker names the missing thing and who can supply it |
| `in_review` | Work finished, waiting for a different agent or Omar |
| `done` | Verified by an agent that did not build it, and the handoff exists |
| `dropped` | Stopped on purpose. Say why |

## Rules

1. Claim before you work: set owner, status and date. Builders only; a read-only agent reports to the owner.
2. One row per task. Never delete a finished row; mark it `done` or `dropped`.
3. Only the current owner edits its row.
4. **Heartbeat:** any update to the row counts, even "still rendering". A row is stale only after 24 hours with no update **and** no heartbeat line. A task `in_progress` with a heartbeat inside 24 hours is never taken by another agent. This matters for GPU renders, which can run for a day.
5. `done` needs a verifier who is not the builder. If no second agent exists, Omar can verify in writing; see `GUARDRAILS.md` § 4.

## Board

| ID | Task | Owner | Status | Next step | Blockers | Updated |
|---|---|---|---|---|---|---|
| EAP-001 | Build the Elite Agent Pack (`command/`, `AGENTS.md`, `CLAUDE.md`) | FreeBuff | in_review | Omar reviews the PR and merges it himself | PR not opened yet: no GitHub credential in the build sandbox. Merge is an Omar gate. | 2026-12-10 |
| EAP-002 | Confirm Duet's exact role in `ROSTER.md` | Omar | done | None. Confirmed 2026-12-10 as Claude Duet, beta, rank 3. Omar can widen or narrow it at any time. | — | 2026-12-10 |
| EAP-003 | Review Agent #1's open `claude/*` branches and record the facts in `MEMORY.md` | FreeBuff | blocked | Push `main` with the merge, then push `elite-agent-pack` | No GitHub credential. The merge `44682cb` is local only. `claude/zealous-ride-ulbyfk` stays unmerged by Omar's decision. | 2026-12-10 |
| EAP-004 | Write access by family, Everest view only, A.R.T. long-form | FreeBuff | done | None. Arena builder is view only too (`MEMORY.md` M-019). Rules are in `ROSTER.md` § Write access. | — | 2026-12-10 |
| EAP-005 | Second brain: move `command/` to `brain/`, add `START_HERE.md`, one role file per agent, `brain_up.py`, and carry the pack (EAP-001, EAP-003 merge) plus `ops/CHAIN_OF_COMMAND.md` to GitHub | Claude | in_review | Omar says yes to merging `claude/second-brain` into `main`; then FreeBuff verifies and closes EAP-001, EAP-003 and this row | Merge to `main` is an Omar gate. Omar to confirm Agent One = Claude and Agent Two = FreeBuff, and Ultron's row in `ROSTER.md`. | 2026-12-11 |
