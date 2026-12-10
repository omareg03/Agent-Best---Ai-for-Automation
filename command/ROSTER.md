# Roster

Rank decides who holds a task when two agents want the same one. A lower number wins.
The role text lives in [`../AGENTS.md`](../AGENTS.md) § Hierarchy. This table adds only rank, write rights and takeover.

| Rank | Agent | Writes files | Sends, posts, pays | Takes over when |
|---|---|---|---|---|
| 0 | **Omar** | — | Yes, he is the only one who does | Never takes a build task |
| 1 | **Claude** | Yes | No, until he approves that exact action | First choice for every task |
| 2 | **FreeBuff** | Yes | No, until he approves that exact action | Claude runs out of credits, or Omar assigns the task |
| 3 | **Duet** | Yes, beta | No, until he approves that exact action | Rank 3: after Claude and FreeBuff. Omar decides when it is used. |
| — | **Everest** | No | No | Never takes a build task |

## Duet — Claude Duet. Confirmed 2026-12-10

Omar confirmed the name, the family and the beta status. His words are quoted in `MEMORY.md` M-009, and that row is the source.

- Builder-class, so it may write files, under every gate in `../AGENTS.md`.
- Beta adds no trust: a different agent verifies before a row is `done`.
- Rank 3, after Claude and FreeBuff, because that is the order Omar listed. When exactly it is used is his call.

## Limits that apply to every builder

1. The gates in [`../AGENTS.md`](../AGENTS.md) § Approval gates apply to every builder, with no exception.
2. No agent may edit this table to give itself a role. Only Omar changes roles, and only he updates this file.
3. A role that is not written here as confirmed is read-only.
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

## Everest

Everest does not build and does not grade a build it helped with. It checks a claim against sources and reports one of two results: **contradicted**, or **no evidence found**. It does not affirm a claim; the builder supplies the evidence for that.
A contradiction blocks the report until the builder fixes it or Omar accepts it in writing.
