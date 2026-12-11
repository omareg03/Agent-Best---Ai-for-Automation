# A.R.T agents — who does what

Any agent or new model starts with `AGENTS.md` at the repo root, then the
files below. Each role has one job and one file it may write.

| # | Role | File | Writes only |
|---|---|---|---|
| 00 | Director | `agents/00_DIRECTOR.md` | `JOB_QUEUE.csv` |
| 01 | Researcher | `agents/01_RESEARCHER.md` | `RESEARCH_<slug>.md` |
| 02 | Creator (editor) | `agents/02_CREATOR.md` | the video file |
| 03 | Overseer (QA) | `agents/03_OVERSEER.md` | its verdict, in chat |
| 04 | Publisher | `agents/04_PUBLISHER.md` | the Metricool posts |
| 05 | Uploader (proof) | `agents/05_UPLOADER.md` | `STATUS_SHEET.csv` |
| 07 | Downloader (footage) | `agents/07_DOWNLOADER.md` | clips in `2. Envato` |
| 08 | Music | `agents/08_MUSIC.md` | `MUSIC_LOG.csv` |
| 09-013 | Scout, Blogger, Imagery, Website and Social Directors | `prompts/art-omni/` | see `OMNI_CONTRACT.md` |
| — | Ultron (Telegram) | `agents/ULTRON.md` | alerts only |
| — | Freebuff (backup) | `agents/FREEBUFF.md` | only while Claude is out of credit |

Every role runs as Claude unless `ops/ACTIVE_AGENT.txt` names Freebuff.
Rules shared by all roles are in `agents/CONTRACT.md`.
