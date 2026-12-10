# Roster

Rank decides who holds a task when two agents want the same one. A lower number wins.
The role text lives in [`../AGENTS.md`](../AGENTS.md) § Hierarchy. This table adds rank, family, sending rights and takeover.

| Rank | Agent | Family | Sends, posts, pays | Takes over when |
|---|---|---|---|---|
| 0 | **Omar** | Human | Yes, he is the only one who does | Never takes a build task |
| 1 | **Claude** | Claude | No, until he approves that exact action | First choice for every task |
| 2 | **FreeBuff** | FreeBuff | No, until he approves that exact action | Claude runs out of credits, or Omar assigns the task |
| 3 | **Duet** | Claude | No, until he approves that exact action | Rank 3: after Claude and FreeBuff. Omar decides when it is used. |
| — | **Everest** | Unknown to us | No | Never takes a build task |

## Write access

The rule is by family, not by agent. Omar, 2026-12-10: *"Only ones allow are Everyone in Claude, and Everyone in FreeBuff. Any other view only."*

| Family | May write files | Who that is today |
|---|---|---|
| Claude | **Yes** | Claude Code, Claude Duet, and any other Claude model Omar adds |
| FreeBuff | **Yes** | FreeBuff builders |
| Everything else | **No. View only.** | Everest, the Arena builder, and any agent not listed in this roster |

A new agent in the Claude or FreeBuff family may write without changing this table. A new agent in any other family is view only until Omar says otherwise.

The **Arena builder** falls under *Everything else*: view only on `arena/*` and everywhere else. Omar confirmed it on 2026-12-10 (`MEMORY.md` M-019). It may read a branch and report. This table counts a commit, a push and a delete as writes, so it may do none of them.

## Duet — Claude Duet. Confirmed 2026-12-10

Omar confirmed the name, the family, the beta status and the write access. His words are quoted in `MEMORY.md` M-009, and that row is the source.

- Every gate in `../AGENTS.md` still applies.
- Beta adds no trust: a different agent verifies before a row is `done`.
- Rank 3, after Claude and FreeBuff, because that is the order Omar listed. When exactly it is used is his call.

## Limits that apply to every builder

1. The gates in [`../AGENTS.md`](../AGENTS.md) § Approval gates apply to every builder, with no exception.
2. No agent may edit this table to give itself a role. Only Omar changes roles, and only he updates this file.
3. An agent whose family is not Claude or FreeBuff is view only until Omar says otherwise.
4. Start and end rituals per [`../AGENTS.md`](../AGENTS.md). This file does not repeat them.

## Takeover order

```text
Claude  →  FreeBuff  →  Duet  →  Omar decides
```

## When you take over

1. Read `../AGENTS.md`.
2. Read `STATE.md`. Find the task. Read the owner, status, next step and blockers.
3. Check the heartbeat date. If the owner updated the row inside 24 hours, the task is live: do not take it. Ask the owner instead.
4. Read the latest entry in `HANDOFF.md`. It says what is verified and what is not.
5. Read the project file named in the handoff.
6. Change the owner in `STATE.md` to your name, with the date. Keep the history row.
7. Do not restart finished work. Trust the handoff only where it shows evidence; re-check anything it marks NOT VERIFIED.

## Everest — view only

Omar set Everest to **view only** on 2026-12-10: it may not write files, update `STATE.md`, post or schedule. His reason: he does not control Everest's models, so he cannot vouch for them. `MEMORY.md` M-016 has the source.

Everest still checks claims. It reports one of two results: **contradicted**, or **no evidence found**. It does not affirm a claim; the builder supplies the evidence for that.
A contradiction blocks the report until the builder fixes it or Omar accepts it in writing.
