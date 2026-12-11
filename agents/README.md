# A.R.T — the agent organization

Start at `brain/START_HERE.md`. Every agent runs on Claude first. Freebuff runs the same
role files only while Claude is out of credit (`agents/BACKUP_FREEBUFF.md`).
Everything A.R.T uses comes from Envato: footage, music and images. A.R.T is
100% real. No AI footage, images or voices.

```
Owner (Omar)
├── SOCIAL MEDIA DEPARTMENT (YouTube, TikTok, Instagram, Facebook; YouTube is the mother channel)
│   ├── 00 Video Director .......... agents/social-media/00_VIDEO_DIRECTOR.md
│   ├── 01 Researcher .............. agents/social-media/01_RESEARCHER.md
│   ├── 02 Elite Downloader ........ agents/social-media/02_ELITE_DOWNLOADER.md
│   ├── 03 Music ................... agents/social-media/03_MUSIC.md
│   ├── 04 Creator (editor) ........ agents/social-media/04_CREATOR.md
│   ├── 05 Overseer Elite Pro (QA) . agents/social-media/05_OVERSEER_ELITE_PRO.md
│   ├── 06 Publisher ............... agents/social-media/06_PUBLISHER.md
│   └── 07 Scout (the spy) ......... agents/social-media/07_SCOUT.md
├── A.R.T BLOG DEPARTMENT
│   ├── 00 Blog Director ........... agents/blog/00_BLOG_DIRECTOR.md
│   ├── 01 Blogger ................. agents/blog/01_BLOGGER.md
│   └── 02 Envato Imagery .......... agents/blog/02_ENVATO_IMAGERY.md
├── IT DEPARTMENT
│   ├── 00 Ultron (head, ethical hacker and programmer) . agents/it/00_ULTRON.md
│   ├── 01 Website Builder ......... agents/it/01_WEBSITE_BUILDER.md
│   └── 02 Systems and Integrations  agents/it/02_SYSTEMS_INTEGRATIONS.md
├── SILENT EVIDENCE DEPARTMENT ..... agents/silent-evidence/README.md (10 agents, AI-made scenes)
└── MY FRENCHIES N' FRIENDS channel  agents/my-frenchies-n-friends/README.md (paused)
```

## The three YouTube channels

| Channel | Status | Agents |
|---|---|---|
| Amazing Random Things (A.R.T) | Active, top priority | The three departments above |
| Silent Evidence | Restarting | `agents/silent-evidence/` (its own department and contract) |
| My Frenchies N' Friends | Paused | `agents/my-frenchies-n-friends/README.md` (title only) |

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

The older prompts in `prompts/art-omni/` stay as reference. Where they differ
from this folder, this folder wins. The old Scout (009) is now
`agents/social-media/07_SCOUT.md`, and the Social Media Director (013) is now part of
the Publisher.
