# START HERE: the A.R.T. second brain

Every agent reads this file first: Claude, FreeBuff, Duet, Ultron, and any new model Omar adds later.
This file holds no rules. It tells you where the rules are, in what order to read them, and which role file is yours.

## Brain up: one command

```bash
python scripts/brain_up.py                  # the briefing: who is active, today's slots, open tasks, last handoff
python scripts/brain_up.py --role uploader  # the same, plus your role file
python scripts/brain_up.py --list           # every role and its file
```

`make brain-up ROLE=<role>` does the same. The script only reads files. It changes nothing.

## Read in this order

| # | File | What it gives you |
|---|---|---|
| 1 | This file | The map |
| 2 | [`../AGENTS.md`](../AGENTS.md) | Hierarchy, start and end rituals, approval gates, anti-hallucination |
| 3 | [`../ops/CHAIN_OF_COMMAND.md`](../ops/CHAIN_OF_COMMAND.md) | Who may act on the channel, the posting slots, the 5-day buffer, the vidIQ gate |
| 4 | [`../ops/ACTIVE_AGENT.txt`](../ops/ACTIVE_AGENT.txt) | The last line names the one agent allowed to touch Metricool right now |
| 5 | [`STATE.md`](STATE.md) | The live task board |
| 6 | Your role file in [`roles/`](roles/) | What your role does, which prompt it runs, what it may and may not do |
| 6b | Your prompt in [`../agents/`](../agents/README.md) | The full prompt, by division (Claude first, Freebuff backup) and department |
| 7 | The newest entry in [`HANDOFF.md`](HANDOFF.md) | What was done last, what is verified and what is not |
| 8 | [`MEMORY.md`](MEMORY.md) | Verified facts. Check here before you state one |

Then do the start ritual in `AGENTS.md`.

## Which file owns which rule

| Topic | Owner file |
|---|---|
| Who may post, schedule or delete; posting slots; buffer; vidIQ gate | `ops/CHAIN_OF_COMMAND.md` |
| Rank, rituals, approval gates, evidence | `AGENTS.md`, with the procedure in `GUARDRAILS.md` |
| Write access by family, takeover order | `ROSTER.md` |
| Live status | `STATE.md` |

The two top files cover different topics. If they ever seem to disagree, stop and ask Omar (`GUARDRAILS.md` § 8). Do not pick one yourself.

## The roles

| Role | File | Played by |
|---|---|---|
| Agent One | [`roles/agent-one.md`](roles/agent-one.md) | Claude (Claude Code and Claude chat), rank 1 |
| Agent Two | [`roles/agent-two.md`](roles/agent-two.md) | FreeBuff, rank 2 |
| Ultron, head of IT | [`roles/ultron.md`](roles/ultron.md) | Ultron, the Telegram master bot |
| Director | [`roles/director.md`](roles/director.md) | The active builder: Video Director or Blog Director |
| Researcher | [`roles/researcher.md`](roles/researcher.md) | The active builder, using `agents/claude-division/social-media/01_RESEARCHER.md` |
| Scout | [`roles/scout.md`](roles/scout.md) | The active builder, using Agent 009 |
| Editor | [`roles/editor.md`](roles/editor.md) | The active builder: Elite Downloader, Music and Creator, checked by Overseer Elite Pro |
| Uploader | [`roles/uploader.md`](roles/uploader.md) | Only the agent named in `ops/ACTIVE_AGENT.txt` |

Agent One and Agent Two are who works. The other six are what the work is. One agent can play several roles, one at a time.

## New model or new agent

1. Read this file, then run the brain-up command.
2. Find your family in [`ROSTER.md`](ROSTER.md) § Write access. Claude family and FreeBuff family may write files. Every other family is view only.
3. A new agent never edits the roster or a rule file to give itself a role. Only Omar does that.
4. Never put a password, API key or token in this repo. It is public. Keys live on the PC, outside git.

## What is not here

- The video pipeline is in `scripts/`, `docs/` and `workflows/`.
- Ultron's own charter stays on the PC with Ultron. Its role here is only the link between the two.
- Secrets. None, ever.
