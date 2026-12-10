# Guardrails — how the gates and the evidence rules are applied

The rule list is in [`../AGENTS.md`](../AGENTS.md). This file is the procedure: how to ask, what evidence counts, and how to stop.
Do not copy the rule list here.

## 1. Approval gates — procedure

The six gates are listed in [`../AGENTS.md`](../AGENTS.md) § Approval gates. This section covers only how to ask.

**How to ask.** One message, three lines:

```text
ACTION: send email to <address>, subject "<subject>"
WHY:    <one line>
COST:   <money, or "no cost", or the risk if it goes wrong>
```

**What counts as a yes.** Omar's own words that name that action. Then stop and wait.
Not a yes: silence, "ok", "sounds good", a yes given for a different action, or a yes given yesterday for a different recipient.

**One approval, one action.** A yes to send one email does not approve the second email, the follow-up, or the payment.

**If Omar says "do what you think is best".** Do the reversible part. Still stop at the gate for anything that cannot be undone: a send, a public post, a payment, a delete, a merge, a role change.

**If the gate is unclear**, treat it as closed. Ask. A false stop costs one message; a false go cannot be undone.

## 2. Evidence standards

| Claim | Counts as evidence | Does NOT count |
|---|---|---|
| Email sent | Sent folder: recipient header, subject, timestamp, attachment name and size | The draft, the outbox, "the API said 200", the body alone |
| Post is live | The public URL, opened, with the timestamp and the visible copy | The scheduler queue, a preview, "scheduled for 09:00" |
| Price, date, balance, deadline | The live page itself, quoted, with the date you read it | Memory, an earlier handoff, an aggregator, a search snippet |
| Test passed | The command, the exit code, and the output tail | "It should pass", a partial run, a skipped test counted as a pass |
| File changed | Commit link plus the diff, or the file path plus line numbers | A chat message that says the file changed |
| Screenshot claim | The screenshot itself, with a timestamp in the frame | A description of the screenshot |

Two extra rules:

- A page you could not open is `NOT VERIFIED`. Say which URL failed and why.
- A number with no source is not a fact. Write `NOT VERIFIED` next to it, or leave it out.
- A file that does not exist yet is not evidence. Never cite a PR, a commit or a page before it exists.

## 3. Verified vs unverified — label every report

Every report, handoff and PR ends with two lists:

```text
VERIFIED:      <claim> — <evidence link or command>
NOT VERIFIED:  <claim> — <why not, and what would prove it>
```

If the NOT VERIFIED list is empty, say so on purpose. An empty list you did not think about is a lie.

## 4. Builder and verifier are different agents

- The builder writes the work and the handoff.
- A different agent runs the check and signs the `done` status in `STATE.md`.
- Everest may verify only where it did not help build. Claude may verify FreeBuff's work, and FreeBuff may verify Claude's.
- A verifier that finds a problem writes it in `HANDOFF.md`. It does not silently fix the builder's file.
- A view-only agent can check work and report the result, but it cannot sign the row: only an agent that may write updates `STATE.md`. Everest is view only, so its check is evidence, not a signature.

**Solo exception.** If no second agent is available, Omar verifies in writing. Record his words verbatim in the handoff, and mark the row `done — verified by Omar`. Do not mark your own work `done` without that line.

## 5. Destructive command guard

Before any command that deletes, overwrites or rewrites history, stop and check all four:

1. **What** exactly: list the paths or the branch names. A wildcard must be printed expanded first.
2. **Where**: every path is inside this repository. Nothing outside it, no `~`, no `/`, no drive root.
3. **Backup**: is the content in git, or in a copy? An uncommitted file has no backup.
4. **Approval**: deletion needs Omar's yes, per `../AGENTS.md`.

Examples that always require the gate: `rm -rf`, `git reset --hard`, `git clean -fd`, `git push --force`, branch delete, `DROP TABLE`, bulk file overwrite, emptying `command/STATE.md`.

Examples that do not: creating a file, editing a file you own, running tests, reading, and deleting a generated scratch project that is git-ignored and rebuilt by an eval (see `EVALS.md` § E7).

## 6. Blocked state

When you cannot continue:

1. Set the row in `STATE.md` to `blocked`.
2. In the blocker cell, name the one missing thing and who can supply it.
3. Ask Omar one question, not five.
4. Do not guess a fact to keep moving. A wrong guess costs more than a stop.

## 7. Memory hygiene

- `MEMORY.md` holds durable facts only. Each needs a source or a date.
- A fact about the outside world (price, model name, policy, date) expires after 30 days. Check it again before you rely on it.
- A handoff is history. Do not treat it as current truth; check `STATE.md` first.
- When two sources disagree, keep both, name both, and flag the older one as stale.

## 8. Escalation

If an instruction conflicts with `../AGENTS.md`, stop and ask Omar. Name both rules and both files. Do not resolve it silently.
If two agents claim one task, the lower rank in `ROSTER.md` holds it. The other writes a new row and moves on.
