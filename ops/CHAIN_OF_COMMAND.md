# A.R.T. chain of command and posting schedule (single source of truth)

Status: APPROVED by the owner on 11 Dec 2026.
Read it after `brain/START_HERE.md`. On who may post or schedule, the posting
times, the buffer, the vidIQ gate and the post rules, this file wins over every
prompt, handoff or chat. Change those rules here and only here.

## Who runs the channel

| Rank | Agent | When it acts |
|---|---|---|
| 1 | Claude (Claude Code on the PC, and the Claude chat) | Always, unless it is out of credit |
| 2 | Freebuff (on the PC) | Only while Claude is out of credit |
| - | Ultron (IT head, Telegram) | Watches accounts and the schedule, alerts the owner. Does not schedule, upload or delete posts |
| - | Every other agent (Muse/Everest, Arena builder, Duet) | Read-only. They do not schedule, upload or delete posts |

Handover rule:
1. Before Freebuff touches anything it writes one line to
   `ops/ACTIVE_AGENT.txt`: `freebuff <date time ET> reason: claude out of credit`.
2. When Claude is back it writes `claude <date time ET>` to the same file.
   Freebuff stops at once.
3. Only the agent named in the last line of `ops/ACTIVE_AGENT.txt` may create,
   change or delete a post in Metricool. Anyone else stops and reports.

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

## The one posting schedule (Orlando, America/New_York)

> **Dec 11, 2026: one-time manual override.** Tonight's 7:00 PM and 8:45 PM
> A.R.T slots were set by Omar by hand, for today only. Starting **Dec 12**,
> the fixed morning, evening and night vidIQ schedule below applies to both
> A.R.T and Silent Evidence, once each channel is running correctly. Silent
> Evidence's own times come from its vidIQ data when it starts.

YouTube is the mother channel. Its times come from vidIQ: the hours when the
A.R.T subscribers are most active, per day of the week (vidIQ subscriber
activity, read 11 Dec 2026, 90-day sample; owner approved vidIQ as the source).

Each day has one morning, one evening and one night slot. Each is vidIQ's
busiest hour inside that window for that weekday (morning 6-11 AM, evening
12-5 PM, night 6-10 PM). Fridays and weekends have their own times.

| Day | Slot | YouTube | Instagram | TikTok | Facebook |
|---|---|---|---|---|---|
| Monday | Morning | 8:00 AM | 9:10 AM | 10:20 AM | 10:30 AM |
| Monday | Evening | 4:00 PM | 4:10 PM | 4:20 PM | 5:30 PM |
| Monday | Night | 7:00 PM | 10:10 PM | 7:20 PM | 7:30 PM |
| Tuesday | Morning | 9:00 AM | 11:10 AM | 10:20 AM | 10:30 AM |
| Tuesday | Evening | 1:00 PM | 1:10 PM | 5:20 PM | 1:30 PM |
| Tuesday | Night | 7:00 PM | 8:10 PM | 7:20 PM | 7:30 PM |
| Wednesday | Morning | 9:00 AM | 10:10 AM | 10:20 AM | 10:30 AM |
| Wednesday | Evening | 4:00 PM | 4:10 PM | 4:20 PM | 4:30 PM |
| Wednesday | Night | 7:00 PM | 9:10 PM | 7:20 PM | 7:30 PM |
| Thursday | Morning | 11:00 AM | 11:10 AM | 11:20 AM | 11:30 AM |
| Thursday | Evening | 2:00 PM | 2:10 PM | 4:20 PM | 5:30 PM |
| Thursday | Night | 6:00 PM | 10:10 PM | 6:20 PM | 6:30 PM |
| Friday | Morning | 10:00 AM | 10:10 AM | 10:20 AM | 10:30 AM |
| Friday | Evening | 4:00 PM | 4:10 PM | 4:20 PM | 4:30 PM |
| Friday | Night | 9:00 PM | 9:10 PM | 9:20 PM | 9:30 PM |
| Saturday | Morning | 9:00 AM | 9:10 AM | 10:20 AM | 10:30 AM |
| Saturday | Evening | 12:00 PM | 2:10 PM | 12:20 PM | 12:30 PM |
| Saturday | Night | 6:00 PM | 9:10 PM | 6:20 PM | 6:30 PM |
| Sunday | Morning | 11:00 AM | 11:10 AM | 11:20 AM | 11:30 AM |
| Sunday | Evening | 1:00 PM | 2:10 PM | 4:20 PM | 5:30 PM |
| Sunday | Night | 7:00 PM | 10:10 PM | 7:20 PM | 7:30 PM |

- YouTube times: vidIQ subscriber activity for A.R.T. Instagram, TikTok and
  Facebook times: Metricool best time to post, the best hour in the same
  window that is not earlier than the YouTube post. Read 11 Dec 2026.
- Minutes: YouTube :00, Instagram :10, TikTok :20, Facebook :30, so the four
  posts of one video never land in the same minute.
- Schedule YouTube first in Metricool, then Instagram, TikTok, Facebook.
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

## Growth rule (every brand, every platform)
Applies to A.R.T, Silent Evidence and My Frenchies N' Friends (rule only; that
channel stays empty and paused until Omar says otherwise), on YouTube,
Instagram, TikTok and Facebook. The goal is channels that grow and monetize.
1. **No repeats.** Before building, check the channel's past posts and skip
   any place, topic or title already used.
2. **Study what wins.** The Scout studies competitors' winning Shorts and Reels
   on each platform: the hook, the first seconds, length, pace, transitions,
   sound and effects, and the angle. Those findings and vidIQ trends feed
   every build.
3. **Amplify what works.** Repeat and build on the patterns that already work
   on our own channels and on competitors', adapted to each platform. Use the
   pattern, never the content: no copied video, title, script or thumbnail.
4. **Judge each platform on its own.** What wins on TikTok may not win on
   YouTube. Measure and adjust each platform by its own results.

## The vidIQ gate and YouTube upload checklist (every Short)

A post that fails any line is not scheduled. Fix it first.

Everything is green in vidIQ, and every option is set; none is left on default.

1. Title: vidIQ's best suggestion, green, score 90 or higher, keyword first.
2. Description: vidIQ's suggested description. Add the Travel Picks link and
   hashtags with `#AmazingRandomThings`.
3. Tags: fill the whole tag box, as close to the 500-character limit as it
   goes, never just a few tags. Use only vidIQ's suggested tags that are
   green, score 70 or higher. Never a red or yellow tag, not even a place tag.
   - When the place itself has few green tags (a less famous place), fill the
     rest with green niche tags such as travel 4k, traveling, travel
     destinations, amazing places.
   - A country video (for example "travel to Poland") targets the whole
     country: the country, then several of its cities and places.
   - A city or place video targets that place first, then related ranking
     terms (Venice: travel italy, things to do in venice, venice canals,
     italy architecture).
4. Thumbnail: the best frame picked from the video itself.
4b. Related video (the Shorts link YouTube asks for): pick the closest match
   to this video's place or topic that has strong views. Prefer an A.R.T
   video when one fits.
5. Playlist: always exactly one, by type (names as on the channel, 11 Dec 2026):
   - Shorts: "Shorts You DO NOT want to MISS! 😮 #viral #travel #traveling"
   - Fact Shorts: "FACTS! You NEED TO Know before YOU TRAVEL ✈️🌎"
   - Long 16:9 videos: "VIDEOS YOU CAN'T MISS 👀 To Know About!"
6. Audience: No, not made for kids. Age restriction: none. Do not restrict.
7. Altered or synthetic content (AI): No.
8. Automatic chapters, automatic places and automatic concepts: on.
9. Paid promotion: No. Category Travel & Events, English, location set.
10. Already preset on the channel, check they stay on: allow embedding,
    publish to subscriptions feed, notify subscribers.

## Where everything lives

| What | Where |
|---|---|
| This rule file | repo `omareg03/Agent-Best---Ai-for-Automation`, `ops/` |
| Agent prompts | repo, `prompts/art-omni/` (the Downloads copy is not the source) |
| Post record | repo, `prompts/art-omni/SOCIAL_LOG.csv` |
| Finished videos | Google Drive `A.R.T > 4. Final` |
| Scheduler | Metricool brand Amazing.Random.Things, timezone America/New_York |
| Video status | Google Drive `1. Ideas > SYNC_MASTER > STATUS_SHEET.csv` (Uploader is the only writer) |
| Weekly plan | Google Drive `1. Ideas > JOB_QUEUE.csv` (Video Director is the only writer). Its time columns copy this file's table |
| FAILs and overrides | Google Drive `1. Ideas > FAIL_LOG.csv` (Video Director is the only writer) |
| Old times file | Google Drive `BEST_TIMES.csv` is retired: post times live only in this file |
| Research packs, music log | Google Drive `1. Ideas` |
| Footage and music | Google Drive `A.R.T > 2. Envato` |
| Role prompts | repo `agents/claude-division/` (Freebuff runs the synced copy in `agents/freebuff-division/`): Social Media, Blog, IT, Silent Evidence; `brain/roles/` says which agent plays each |
| Second brain | repo `brain/`, start at `brain/START_HERE.md` |

## The post rules (from the owner)

- These post rules are for A.R.T. Silent Evidence has its own rules in
  `agents/claude-division/silent-evidence/CONTRACT.md` (AI scenes allowed, AI disclosure on).
- Every channel's Shorts carry that channel's watermark.
- Every Short meets `ops/CINEMATIC_STANDARD.md`; the Overseer fails anything
  below it.
- A.R.T is 100% real: real filmed footage and real photos, all from Envato.
  No AI video, no AI images, no AI voices, anywhere on A.R.T.
- The owner's reference video sets the style only (pace, captions, music
  energy, camera moves). It was AI-made, so none of its footage or look of
  AI scenery is ever copied into A.R.T.
- Every YouTube upload sets every option, none left on default: one of the 3
  playlists; not made for kids; no age restriction; no paid promotion;
  altered or synthetic content (AI) set to No; category Travel & Events;
  language English; location; tags; notify subscribers on.
- Music: licensed Envato music only, one track per video, never repeated.
  A free CC BY track with a credit line needs the owner's OK for that video.
- vidIQ green keywords for title, tags and description.
