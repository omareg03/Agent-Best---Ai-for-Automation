# A.R.T. chain of command and posting schedule (single source of truth)

Status: PROPOSED. Owner must confirm before any agent uses it.
Every agent reads this file first. If any other prompt, handoff or chat
disagrees with this file, this file wins. Change a rule here and only here.

## Who runs the channel

| Rank | Agent | When it acts |
|---|---|---|
| 1 | Claude (Claude Code on the PC, and the Claude chat) | Always, unless it is out of credit |
| 2 | Freebuff (on the PC) | Only while Claude is out of credit |
| - | Every other agent (Muse/Everest, Arena builder, Ultron, Duet) | Read-only. They do not schedule, upload or delete posts |

Handover rule:
1. Before Freebuff touches anything it writes one line to
   `ops/ACTIVE_AGENT.txt`: `freebuff <date time ET> reason: claude out of credit`.
2. When Claude is back it writes `claude <date time ET>` to the same file.
   Freebuff stops at once.
3. Only the agent named in the last line of `ops/ACTIVE_AGENT.txt` may create,
   change or delete a post in Metricool. Anyone else stops and reports.

## The one posting schedule (Orlando, America/New_York)

| Slot | YouTube Short | TikTok, Instagram Reel, Facebook Reel |
|---|---|---|
| 1 | 2:45 PM | same day, 2:50 / 2:55 / 3:00 PM |
| 2 | 5:45 PM | 5:50 / 5:55 / 6:00 PM |
| 3 | 8:45 PM | 8:50 / 8:55 / 9:00 PM |

- Mon-Fri, up to 3 Shorts a day. (OWNER: confirm 3 a day and the days.)
- Every post is in Metricool by 12:00 PM the day before. Never create a post
  less than 2 hours before its slot.
- One video per slot. Never two videos in the same hour.
- Facebook Reels: turn OFF "also share to Instagram". Instagram gets its own post.
- The 8:00-10:50 PM build block on the PC must not block slot 3: posts are
  already in Metricool, so nothing has to run at 8:45 PM.

## Where everything lives

| What | Where |
|---|---|
| This rule file | repo `omareg03/Agent-Best---Ai-for-Automation`, `ops/` |
| Agent prompts | repo, `prompts/art-omni/` (the Downloads copy is not the source) |
| Post record | repo, `prompts/art-omni/SOCIAL_LOG.csv` |
| Finished videos | Google Drive, one folder: (OWNER: pick `4. Final` or `Videos for Upload - Claude`) |
| Scheduler | Metricool brand Amazing.Random.Things, timezone America/New_York |
| Video status | `STATUS_SHEET.csv` (OWNER: confirm its one location) |

## The post rules (from the owner)

- One of the 3 playlists; not made for kids; no age restriction; no paid
  promotion; AI use No for real footage.
- Music: licensed Envato music. No credit lines for music, stock or tools in
  captions.
- vidIQ green keywords for title, tags and description.
