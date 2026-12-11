# A.R.T — the agent organization

Start at `brain/START_HERE.md`.

## Two divisions, the same prompts
| Division | Folder | When it works |
|---|---|---|
| Claude (rank 1) | `agents/claude-division/` | Always first. Becomes the full-time agent once the channels earn money. |
| Freebuff (rank 2) | `agents/freebuff-division/` | Only while `ops/ACTIVE_AGENT.txt` says `freebuff` (Claude out of credit). |

Both divisions hold the same department prompts. Edit the Claude division, then
run `python scripts/sync_divisions.py`; a test fails if they differ. Only these
two divisions may pull, write, change files or open pull requests. Every other
tool or agent is read-only.

Paths below are inside a division folder, for example
`agents/claude-division/social-media/00_VIDEO_DIRECTOR.md`.
Everything A.R.T uses comes from Envato: footage, music and images. A.R.T is
100% real. No AI footage, images or voices.

```
Owner (Omar)
├── SOCIAL MEDIA DEPARTMENT (YouTube, TikTok, Instagram, Facebook; YouTube is the mother channel)
│   ├── 00 Video Director .......... social-media/00_VIDEO_DIRECTOR.md
│   ├── 01 Researcher .............. social-media/01_RESEARCHER.md
│   ├── 02 Elite Downloader ........ social-media/02_ELITE_DOWNLOADER.md
│   ├── 03 Music ................... social-media/03_MUSIC.md
│   ├── 04 Creator (editor) ........ social-media/04_CREATOR.md
│   ├── 05 Overseer Elite Pro (QA) . social-media/05_OVERSEER_ELITE_PRO.md
│   ├── 06 Publisher ............... social-media/06_PUBLISHER.md
│   └── 07 Scout (the spy) ......... social-media/07_SCOUT.md
├── A.R.T BLOG DEPARTMENT
│   ├── 00 Blog Director ........... blog/00_BLOG_DIRECTOR.md
│   ├── 01 Blogger ................. blog/01_BLOGGER.md
│   └── 02 Envato Imagery .......... blog/02_ENVATO_IMAGERY.md
├── IT DEPARTMENT
│   ├── 00 Ultron (head, ethical hacker and programmer) . it/00_ULTRON.md
│   ├── 01 Website Builder ......... it/01_WEBSITE_BUILDER.md
│   └── 02 Systems and Integrations  it/02_SYSTEMS_INTEGRATIONS.md
├── SILENT EVIDENCE DEPARTMENT ..... silent-evidence/README.md (10 agents, AI-made scenes)
└── MY FRENCHIES N' FRIENDS channel  my-frenchies-n-friends/README.md (paused)
```

## The three YouTube channels

| Channel | Status | Agents |
|---|---|---|
| Amazing Random Things (A.R.T) | Active, top priority | The three departments above |
| Silent Evidence | Restarting | `silent-evidence/` (its own department and contract) |
| My Frenchies N' Friends | Paused | `my-frenchies-n-friends/README.md` (title only) |

## One job each, one file each

| Agent | Its one job | The only file it writes |
|---|---|---|
| Video Director | Plans 3 videos a day, 5 days ahead; runs the hand-offs | `JOB_QUEUE.csv` |
| Researcher | One place becomes one verified research pack | `RESEARCH_<slug>.md` |
| Elite Downloader | 12 real Envato clips per video, highest resolution | `2. Envato/<Place>/` + clip log |
| Music | One Envato track per video | `MUSIC_LOG.csv` |
| Creator | Cuts the 30.00 s video | the video file in `4. Final` |
| Overseer Elite Pro | Passes or fails the video and its YouTube text | its verdict |
| Publisher | The only agent that touches Metricool and YouTube | the posts + `STATUS_SHEET.csv` |
| Scout | Studies the biggest travel Shorts channels and turns what works into tests | `SCOUT_REPORT_<date>.md` |
| Blog Director | Picks 3 blog topics a week from the best Shorts | `BLOG_CALENDAR.csv` |
| Blogger | Writes and publishes the blog post | the post + `BLOG_LOG.csv` |
| Envato Imagery | 3-5 real Envato photos per post | `img/<slug>/` + `IMAGE_LOG.csv` |
| Ultron (IT head) | Code, automation, defensive security, daily health report | code on its own branch |
| Website Builder | The A.R.T site's code, speed, schema and deploys | the site repo |
| Systems and Integrations | Keeps every tool connected and configured; proposes automations | the tool list in `brain/MEMORY.md` |

The old Omni chat prompts were removed on Dec 11, 2026. The few files left in
`prompts/art-omni/` (site details and logs) are reference only; where they
differ from this folder, this folder wins. The old Scout (009) is now
`social-media/07_SCOUT.md`, and the Social Media Director (013) is now part of
the Publisher.
