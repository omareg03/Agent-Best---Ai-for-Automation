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

YouTube is the mother channel. Its times come from vidIQ: the hours when the
A.R.T subscribers are most active, per day of the week (vidIQ subscriber
activity, read 11 Dec 2026, 90-day sample; owner approved vidIQ as the source).

| Day | YouTube slot 1 | Slot 2 | Slot 3 |
|---|---|---|---|
| Monday | 8:00 AM | 4:00 PM | 7:00 PM |
| Tuesday | 9:00 AM | 1:00 PM | 7:00 PM |
| Wednesday | 9:00 AM | 4:00 PM | 7:00 PM |
| Thursday | 11:00 AM | 2:00 PM | 6:00 PM |
| Friday | 10:00 AM | 4:00 PM | 9:00 PM |
| Saturday | 9:00 AM | 12:00 PM | 6:00 PM |
| Sunday | 8:00 AM | 11:00 AM | 7:00 PM |

- TikTok, Instagram and Facebook post the same video after YouTube:
  TikTok +10 min, Instagram +20 min, Facebook +30 min.
- Refresh the table from vidIQ on the first Monday of each month. Change it
  here only.
- Volume: 3 videos a day x 4 platforms = 12 posts a day, 84 posts (21 videos)
  a week.
- Buffer: keep at least 5 days scheduled in Metricool at all times, always
  covering Monday to Friday (15 videos, 60 posts). Weekends may run lighter
  when the 21 videos are not all ready.
- Production runs ahead of the calendar, not on the day. Never create a post
  for today or tomorrow unless the buffer rule is already met.
- One video per slot. If a video is not ready, the slot stays empty; do not
  move another video into it at a random time.
- Facebook Reels: turn OFF "also share to Instagram". Instagram gets its own post.
- Posts are already in Metricool, so the 8:00-10:50 PM build block on the PC
  does not stop the evening slots.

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
