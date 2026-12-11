# The command pack

One rule set, one live state, one handoff protocol. Every agent reads the same files.
No separate repo. No folder per agent. No second copy of the rules.

## How a task moves

```text
Omar gives the task
   ↓
Agent does the START ritual   AGENTS.md → brain/STATE.md → project file → claim the task
   ↓
Agent does the work
   ↓
Agent does the END ritual     update STATE.md → write HANDOFF.md
   ↓
A different agent verifies    brain/EVALS.md, evidence rules in GUARDRAILS.md
   ↓
Omar approves the gates       send · post · pay · delete · merge · rule change
```

A task is done when the handoff exists. Work with no handoff is not done, even if the work is good.

## The files

| File | Holds | Read it |
|---|---|---|
| [`../AGENTS.md`](../AGENTS.md) | Master rules: hierarchy, rituals, gates, anti-hallucination | First, every task |
| [`../CLAUDE.md`](../CLAUDE.md), [`../GEMINI.md`](../GEMINI.md) | Pointers for Claude and Gemini. No rules. | At session start |
| [`START_HERE.md`](START_HERE.md) | The map: reading order, rule owners, the roles. No rules. | First, before `AGENTS.md` |
| [`roles/`](roles/) | One file per role: Agent One, Agent Two, Ultron, Director, Researcher, Scout, Editor, Uploader | When you take a role |
| [`../ops/CHAIN_OF_COMMAND.md`](../ops/CHAIN_OF_COMMAND.md) | Who acts on the channel, slots, buffer, vidIQ gate | Before any post or schedule |
| [`ROSTER.md`](ROSTER.md) | Rank, family, write access, takeover order | When you take over or hand off |
| [`STATE.md`](STATE.md) | Live board: task, owner, status, next step, blockers | Start and end of every task |
| [`HANDOFF.md`](HANDOFF.md) | Handoff template and the recent entries, newest first. A worked takeover example is in `EVALS.md` § E6. | End of every task |
| [`MEMORY.md`](MEMORY.md) | Durable verified facts. Each has a source or a date. | Before you state a fact |
| [`GUARDRAILS.md`](GUARDRAILS.md) | How the gates and the evidence rules are applied | Before any gate, send, post or delete |
| [`EVALS.md`](EVALS.md) | 10 golden tasks with pass and fail criteria | When you verify another agent |

## Who owns which rule — one source each

| Rule | Owner file | The other files |
|---|---|---|
| Hierarchy, rituals, gate list, anti-hallucination list | `AGENTS.md` | Link to it, never restate it |
| How to prove a claim, how to ask Omar, blocked state | `GUARDRAILS.md` | Do not repeat the list from `AGENTS.md` |
| Current task and status | `STATE.md` | No other file carries live status |
| Last handoff detail | `HANDOFF.md` | `STATE.md` holds only the one-line status |
| Long-lived facts | `MEMORY.md` | Handoffs are history; memory is durable |

If a file needs a rule that another file already owns, link to the owner. Do not copy the text.

A second copy is a bug, not a style choice. Check for drift before a rules change ships:

```bash
# Sections that only AGENTS.md may own. Any hit here is a duplicate that must become a link.
grep -rn -E "^## (Approval gates|Anti-hallucination|Start ritual|End ritual)" brain/
```

The command prints nothing on a clean pack. The `^` anchor stops it from matching its own text. It is a check, not a promise.

## Patterns studied, no code copied

Checked 2026-12-10 with the GitHub licence API.

| Repo | Licence | Pattern taken |
|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | No licence file found (API returned `null`) | `SKILL.md` front matter with `name` + `description`; the repo already uses it in `skills/youtube-seo-team/SKILL.md` |
| [wshobson/agents](https://github.com/wshobson/agents) | MIT | Write the rule once in Markdown, adapt per tool (this repo uses `AGENTS.md` + a thin `CLAUDE.md`) |
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | MIT | Files are the memory: `STATE.md` + `HANDOFF.md` survive a lost session |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | MIT | Define → plan → build → verify → review → ship, as the task shape |
| [garrytan/gstack](https://github.com/garrytan/gstack) | MIT | Destructive-command guard; a PR carries its own evidence |
| [bytedance/deer-flow](https://github.com/bytedance/deer-flow) | MIT | Harness, subagents, memory and sandbox as separate concerns |
| [microsoft/SkillOpt](https://github.com/microsoft/SkillOpt) | MIT | A rule change ships only after a validation run (see `EVALS.md`) |

No text or code was copied from these repos. `anthropics/skills` has no licence file, so its text is all rights reserved: patterns only.

## Boundaries

- The pack does not run the video pipeline. The pipeline stays in `scripts/`, `docs/` and `workflows/`.
- The pack does not add a framework. No ECC, Hermes, DeerFlow, Mem0 or LangGraph code is installed.
- `arena/*` and `claude/*` branches are not part of the pack. Do not merge, rebase or delete them without Omar's yes in writing. He approved one merge: `claude/happy-johnson-smwddy` on 2026-12-10 (`MEMORY.md` M-020).
