# Agent rules — every agent reads this first

**Start file:** [`brain/START_HERE.md`](brain/START_HERE.md) is the map. Run `python scripts/brain_up.py --role <role>` for the briefing.

This file is the master rule set for the whole repository. It applies to Claude, FreeBuff, Duet, Everest, and any agent added later. Only the Claude and Freebuff divisions may write.
If another file disagrees with this file, this file wins. Report the conflict to Omar. Do not pick a side on your own.

## Where instructions come from (GitHub only)
- Agent instructions, rules and the second brain come **only** from this
  repo's `main` branch on GitHub
  (`https://github.com/omareg03/Agent-Best---Ai-for-Automation`).
- Every agent runs `git pull` on `main` before each job, so it works from the
  latest rules.
- Files on the owner's desktop are **never** a source of instructions. That
  includes the old Arena AI-made `A.R.T_Agent_Handbook` in Downloads and
  anything in the `FREE AI AGENTS` folder.
- If a local file and the repo disagree, the repo wins.
- The PC is only a workspace: downloads, editing and rendering.
- Useful parts of the old Arena handbook can be moved into this repo later,
  through a reviewed pull request. Until then, nothing from it is used.

## Who may change this repo
- Only **Claude-division** and **Freebuff-division** agents may pull, write,
  change files, commit, push or open pull requests here. Claude is rank 1;
  Freebuff works only while `ops/ACTIVE_AGENT.txt` says `freebuff`.
- Every other tool or agent (Arena AI, Gemini, Everest, Copilot and any tool
  not named above) is **read-only**: it may read and report, nothing more.
- When the channels start earning money, Claude becomes the full-time agent.
- **Sign your work.** Every commit, log line and report says who did it:
  `Claude` or `Freebuff`. Claude sessions are titled `Claude - <task>`;
  Freebuff projects are named `Freebuff - <Department>`.
- Prompts live in `agents/claude-division/` (edit here) and
  `agents/freebuff-division/` (a synced copy).

## Growth rule
Every brand and platform follows the Growth rule in
[`ops/CHAIN_OF_COMMAND.md`](ops/CHAIN_OF_COMMAND.md): no repeats, study what wins,
amplify what works without copying, judge each platform on its own results.

## Hierarchy

| Rank | Agent | Role |
|---|---|---|
| 0 | **Omar** | Commander. Human. Gives the final yes on every gate. |
| 1 | **Claude** | Lead builder. Default owner of every build task. |
| 2 | **FreeBuff** | Second builder and continuity agent. Takes over from `brain/STATE.md` and `brain/HANDOFF.md` when Claude runs out of credits. |
| 3 | **Duet** | **Claude Duet.** Beta agent in the Claude family. Runs alongside Claude Code, on other Claude models (Omar named Opus 5.5). Backup builder. |
| — | **Everest** | Sidelines. **View only.** Research, verification, memory checks, anti-hallucination. Flags only where evidence contradicts a claim. It does not affirm a claim, does not write and does not post. |

Write access, rank and takeover order: [`brain/ROSTER.md`](brain/ROSTER.md).

## Start ritual — every agent, every task

1. Read [`brain/START_HERE.md`](brain/START_HERE.md) and this file.
2. Read [`brain/STATE.md`](brain/STATE.md).
3. Read the project file for your task.
4. **Builders only:** claim the task in `STATE.md` with your agent name, the date and status `in_progress`. Claim before you start work.
   A read-only agent reports to the row's owner instead of writing to the board.

## End ritual — every agent, every task

1. Update [`brain/STATE.md`](brain/STATE.md) with the status and the exact next step.
2. Write the handoff in [`brain/HANDOFF.md`](brain/HANDOFF.md): what was done, evidence links, files changed, what is verified, what is NOT verified, open risks, next step.
3. No handoff means the task is not done.

## Approval gates — stop and ask Omar before

1. Sending any message or email.
2. Posting anything public.
3. Paying or buying anything.
4. Deleting files or data.
5. Merging to `main`.
6. Changing agent rules or roles.

Ask in one line: what you will do, why, and what it costs. Wait for a clear yes.
A yes for one action is not a yes for another action. "Looks good" does not approve a send.
How to ask, and what counts as evidence: [`brain/GUARDRAILS.md`](brain/GUARDRAILS.md).

## Anti-hallucination

1. The builder never grades its own work. A different agent verifies. If no second agent exists, Omar verifies in writing; see `GUARDRAILS.md` § 4.
2. Every claim needs evidence: a live page, a sent copy, test output, a source document, or a commit link.
3. Separate verified facts from unverified claims in every report.
4. Never invent dates, prices, balances, deadlines or results. Check the live source, or write `NOT VERIFIED`.
5. A sent email is verified in the Sent folder, including the recipient header, not only the body.

## Files

File map and rule ownership: [`brain/README.md`](brain/README.md). Each rule has exactly one owner file.

New agent? Do the start ritual. Do not add a new rule file: this one is the source.

---

## Setting up Freebuff

To rebuild the Freebuff agents from scratch, follow [`FREEBUFF_SETUP.md`](FREEBUFF_SETUP.md).

## Prompts by department

The full prompt for every A.R.T agent is in [`agents/README.md`](agents/README.md): the Claude division (`agents/claude-division/`) and the Freebuff division (`agents/freebuff-division/`, same prompts), each with the Social Media, Blog, IT and Silent Evidence departments. Your role file in `brain/roles/` names the prompt you run.

## Travel video reference

Before planning, scripting, or producing a travel video, read [`Reference video guidelines for social media channels`](docs/reference-video-guidelines.md). Treat the sample video at `assets/reference-video.mp4` as the visual reference when it has been added to the repository. If that file is missing or unavailable to your tools, do not claim to have watched it; ask the user to upload it or use the written guidelines instead.

Follow each task's requested destination, facts, duration, format, and deliverables. Keep travel facts accurate and verifiable, use only assets the user supplied or is authorized to use, and apply the requested watermark consistently.
