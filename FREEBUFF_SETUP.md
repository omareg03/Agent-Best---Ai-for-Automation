# Freebuff setup — start from scratch

Freebuff is agent #2. It works **only when Claude is out of credit** and
`ops/ACTIVE_AGENT.txt` names `freebuff`. When Claude is working, Freebuff agents
read and prepare; they do not publish anything.

## 1. One folder for everything
1. Delete the old Freebuff projects and chats.
2. Put one copy of this repo on your PC, for example
   `C:\Agents\Agent-Best---Ai-for-Automation`
   (`git clone https://github.com/omareg03/Agent-Best---Ai-for-Automation`).
3. Before each job, update it: `git pull` in that folder. The repo on GitHub
   is the only source of instructions; never paste prompts from desktop files.

Every Freebuff project below opens **that same folder**, so every agent sees the
same rules, brain and prompts. Do not copy prompts into other folders.

## 2. Freebuff projects to create (one per department)
| Freebuff project | Folder to open |
|---|---|
| Freebuff - Social Media | `C:\Agents\Agent-Best---Ai-for-Automation` |
| Freebuff - A.R.T Blog | same folder |
| Freebuff - IT | same folder |
| Freebuff - Silent Evidence | same folder (paused until you start it) |

## 3. One chat per agent
Name each chat exactly as below. Make its first message:
`Read AGENTS.md, then <file>, and follow it. You are <name>.`

**Freebuff - Social Media**
| Chat name | File | May touch |
|---|---|---|
| Video Director | `agents/freebuff-division/social-media/00_VIDEO_DIRECTOR.md` | `JOB_QUEUE.csv`, `brain/STATE.md` |
| Researcher | `agents/freebuff-division/social-media/01_RESEARCHER.md` | research packs in Drive `1. Ideas` |
| Elite Downloader | `agents/freebuff-division/social-media/02_ELITE_DOWNLOADER.md` | Envato downloads, Drive footage folders |
| Music | `agents/freebuff-division/social-media/03_MUSIC.md` | Envato music, `MUSIC_LOG.csv` |
| Creator | `agents/freebuff-division/social-media/04_CREATOR.md` | Drive `4. Final` (new files only) |
| Overseer Elite Pro | `agents/freebuff-division/social-media/05_OVERSEER_ELITE_PRO.md` | PASS/FAIL notes only |
| Publisher | `agents/freebuff-division/social-media/06_PUBLISHER.md` | Metricool, YouTube Studio, `STATUS_SHEET.csv` |
| Scout | `agents/freebuff-division/social-media/07_SCOUT.md` | its weekly report only |

**Freebuff - A.R.T Blog**
| Chat name | File | May touch |
|---|---|---|
| Blog Director | `agents/freebuff-division/blog/00_BLOG_DIRECTOR.md` | blog plan |
| Blogger | `agents/freebuff-division/blog/01_BLOGGER.md` | post drafts |
| Envato Imagery | `agents/freebuff-division/blog/02_ENVATO_IMAGERY.md` | Envato images for posts |

**Freebuff - IT**
| Chat name | File | May touch |
|---|---|---|
| Ultron (head) | `agents/freebuff-division/it/00_ULTRON.md` | read-only on posts; code in this repo |
| Website Builder | `agents/freebuff-division/it/01_WEBSITE_BUILDER.md` | website code |
| Systems and Integrations | `agents/freebuff-division/it/02_SYSTEMS_INTEGRATIONS.md` | connections and settings |

**Freebuff - Silent Evidence** (create when you start it): one chat per file in
`agents/freebuff-division/silent-evidence/`, 00 Director to 09 Publisher (10 chats, including the Story Writer), same pattern.

## 4. The rules every chat follows
- Sign every commit, log line and report as **Freebuff**.
- **Only the Publisher** schedules or publishes, in Metricool or YouTube, and
  only after the Overseer gives a PASS.
- **No agent** publishes, unpublishes, deletes or reschedules a post on its own.
  A time change happens only when you ask for it.
- Freebuff acts only while `ops/ACTIVE_AGENT.txt` says `freebuff`. Otherwise it
  stops at "ready for review".
- Posting times, the upload checklist and the vidIQ rules are in
  `ops/CHAIN_OF_COMMAND.md`. Nobody changes that file without your OK.
- Never paste passwords, API keys or tokens into the repo; it is public.

## 5. Handing over when Claude runs out of credit
1. Edit `ops/ACTIVE_AGENT.txt` to `freebuff <date> <time> ET`.
2. Open the Video Director chat and say: "Claude is out of credit. Read
   `brain/HANDOFF.md` and continue."
3. When Claude is back, set the file to `claude ...` again.
