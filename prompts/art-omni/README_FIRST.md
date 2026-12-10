# A.R.T. ART OMNI — three web agents and two directors

Prepared: 10 December 2026, Orlando ET.
Folder: `C:\Users\oegar\Downloads\ART OMNI AGENT PROMPTS`.
GitHub copy: `omareg03/Agent-Best---Ai-for-Automation`, `prompts/art-omni/`.
Blog repo: `art-blog` (local; publish as `omareg03/art-blog`). The old
`omareg03/art-picks` still builds the live site; retire it after the switch. See
`REPO_MOVE.md`.

This folder adds three web agents and two directors to the A.R.T. channel: a
Website Director for the blog and a Social Media Director for the four social
channels. They work beside the nightly video chain, not inside it.

## The three agents

1. **SCOUT (the spy)** — `AGENT_009_SCOUT.md`
   Watches travel channels with 1,000+ subscribers, strong median views and steady
   uploads. It reports what is selling, what is trending and what is unique. It
   gives the Website Director 3 test cards for the next week. YouTube is first.
   It uses public data only and never downloads a competitor video.
2. **BLOGGER** — `AGENT_010_BLOGGER.md`
   Writes 3 posts a week: Monday, Wednesday and Friday at 9:00 AM ET. Each post is
   a travel guide for one of the week's best Shorts. It uses the site's existing
   build, schema, sitemap and `llms.txt`. It adds the affiliate picks and the
   disclosure. It does not post to social media.
3. **IMAGERY** — `AGENT_011_IMAGERY.md`
   Finds 3-5 real Envato images per post, checks the exact place, records the
   license, writes the alt text and captions, and makes the 1600 WebP and 1200 JPEG
   files. No AI images. No competitor frames.

Agents 009-011 report to **Agent 012, Website Director**, every day
(`AGENT_012_WEBSITE_DIRECTOR.md`). On Friday it uses `DIRECTOR_OMNI.md` in a
separate chat for the topic pick and the review.

**Agent 013, Social Media Director** (`AGENT_013_SOCIAL_MEDIA_DIRECTOR.md`) owns
YouTube Shorts, TikTok, Instagram Reels and Facebook Reels. The Publisher reports
to it. It schedules in Metricool and keeps `SOCIAL_LOG.csv`. The two directors
hand off two links: the live blog URL goes to social, and the Short URL goes to
the blog.

The nightly video production chain is unchanged.

Read `OMNI_CONTRACT.md` first. It holds the rules, the schedule, the single-writer
table and the quality gate.

## Access status — 10 December 2026

**Google Search Console: works.**
The PC's Chrome has the property open:
`https://search.google.com/search-console?resource_id=https://amazing-random-things.onrender.com/`
The page title is "Overview." The account is `oegarcia1984@gmail.com`, the same
account as the YouTube channel. The property was verified on 3 December 2026. The
YouTube channel was connected to Search Console on 4 December 2026. The emails from
`sc-noreply@google.com` confirm both.

**Render: works.**
Service `amazing-random-things`, static site, repo `omareg03/art-picks` (until the
switch to `art-blog`), branch `main`, build `python3 build.py`, publish `dist`, URL
`https://amazing-random-things.onrender.com`. The live blog has 3 posts:
Rio de Janeiro, fish farms, and the Sydney Opera House roof tiles.

**GitHub: blocked.**
The blog repo `omareg03/art-picks` is private. The PC's `gh` is not signed in:
`gh auth status` says "You are not logged into any GitHub hosts." The page for
`https://github.com/omareg03/art-picks` shows "Page not found." A `git clone`
stops at the sign-in prompt, and there is no saved clone on the PC. The public
"Best Agents AI" repo `omareg03/Agent-Best---Ai-for-Automation` is visible. I did
not push the prompts and I did not publish a post. A new private source repo is
ready in the workspace as `art-blog`. It holds the full live site and a build that
passes. It is not on GitHub yet.

To unblock, do one of these on the PC:
- Sign in to GitHub as `omareg03` in Chrome, then run `gh auth login`.
- Or save a fine-grained token in Freebuff under Settings → Project settings →
  Secrets as `GITHUB_TOKEN`, with access to create `art-blog` (Contents:
  read/write) and to `Agent-Best---Ai-for-Automation` (Contents: read/write, if you
  want the prompt copy pushed). Do not paste the token in chat.

**Envato: works.**
The PC's browser is signed in to Envato Elements. The sidebar shows the owner and
the workspace "Amazing Random Things -A.R.T" (20 AI credits; plan resets 1 Jan
2027). A test download of a real Pamukkale photo (travertine terraces, contributor
`fokkebok`) completed. The Imagery agent can start when its row opens.

**vidIQ and YouTube data: not ready.**
The vidIQ app is listed in Freebuff, but its tools did not load in this session. A
YouTube Data API key is not set on the PC. The Scout marks the gaps `NO DATA` until
one of the two is available. Add `YOUTUBE_API_KEY` to the project secrets, or
reconnect vidIQ, if you want the full scan.

**Metricool and the 4 channels: not checked.**
A post stays a DRAFT in Metricool until the owner gives the written OK. Agent 013
checks the Metricool session and the 4 channel connections before its first post.
If one is missing, it reports `BLOCKED: Metricool` or the platform name.

**Competitor list: empty.**
`COMPETITORS.csv` is a header only. The owner must add the saved channels from
vidIQ and the channels outside vidIQ. The Scout can start with the vidIQ tracked
list, but it will not invent the rest.

**Google Search Console queries: no export yet.**
The Blogger uses the primary keyword from the Website Director. If
`GSC_QUERIES.csv` is missing, the Blogger marks the keyword source `NO GSC DATA`
and does not invent search volume. The Website Director can export the top queries
when you want real numbers.

## The schedule

`Director` in the table means the Website Director. The social rows name the
Social Director.

| When | Owner | Work |
|---|---|---|
| Monday 7:00 AM | Scout | Weekly report by 8:00 AM |
| Monday 8:15 AM | Director | Read the report; choose the tests |
| 3 days before a post, 5:00 PM | Blogger | Outline and image brief |
| 2 days before a post, 5:00 PM | Imagery | 3-5 images and the image log |
| 1 day before a post, 5:00 PM | Blogger | Draft, local build, self-check |
| Mon / Wed / Fri 8:30 AM | Blogger | Commit; Render deploys |
| Mon / Wed / Fri 9:00 AM | Blogger | Live URL, images and schema check |
| Friday 12:00 PM | Director | Pick the 3 topics; open the calendar |
| Friday 4:00 PM | Director | OMNI review; next week's calendar |
| Every work day, 10:00 AM | Social Director | Plan the day's posts; check the video and the blog link |
| 12:15 / 1:15 / 6:15 / 7:15 PM | Social Director | Check each platform after its post |
| Friday 5:00 PM | Social Director | Social review; next week's plan |

The blog does not run inside the 8:00-10:50 PM video block. Do not shut down the PC.

## The files

- `AGENT_009_SCOUT.md` — the spy prompt.
- `AGENT_010_BLOGGER.md` — the blog prompt.
- `AGENT_011_IMAGERY.md` — the image prompt.
- `DIRECTOR_OMNI.md` — the Website Director's Friday prompt.
- `OMNI_CONTRACT.md` — the rules.
- `OMNI_QUEUE.csv` — the weekly support plan. The Website Director is the only
  writer.
- `BLOG_CALENDAR.csv` — the three post slots. The Website Director is the only
  writer.
- `COMPETITORS.csv` — the owner's saved channel list. The Website Director adds.
- `GSC_QUERIES.csv` — the Search Console query export. The Website Director adds.
- `SCOUT_LOG.csv` — the Scout's weekly snapshots.
- `SCOUT_CANDIDATES.csv` — discovered channels for the Website Director to approve.
- `SCOUT_REPORT_TEMPLATE.md` — the one-page report shape.
- `BLOG_BRIEF_TEMPLATE.md` — the Blogger's image brief.
- `BLOG_LOG.csv` — the published-post record.
- `IMAGE_LOG.csv` — the image license and place record.
- `OMNI_FAIL_LOG.csv` — the support-agent FAIL and override record.
- `REPO_MOVE.md` — the new `art-blog` repo and the Render switch.
- `DRY_RUN_PAMUKKALE.md` — the first test.
- `AGENT_013_SOCIAL_MEDIA_DIRECTOR.md` — the social director prompt.
- `SOCIAL_LOG.csv` — the social post record. The Social Media Director is the only
  writer.

Quote fields that contain commas. Use UTF-8. Do not add a row to a file you do not
own.

## First run order

1. **Publish the new repo.** Sign in as `omareg03` on the PC and follow
   `REPO_MOVE.md`. The repo must be on GitHub and granted to the Render GitHub app
   before the switch. The blog cannot publish without this.
2. **Fill `COMPETITORS.csv`.** Add the saved channels. At minimum, add the ones
   that are not in vidIQ. The Scout can start with the vidIQ tracked list, but your
   saved list is the real source.
3. **Envato is ready.** The session is signed in and a test download worked. No
action needed.
4. **Run the dry run.** `DRY_RUN_PAMUKKALE.md` uses the existing Pamukkale research
   pack. The dry-run brief row is open for the Blogger. The Blogger writes the
   brief; the Imagery gets 3-5 real images (target 5); the Blogger writes one post
   and builds it locally. Do not publish. You review the sample.
5. **Fix what the dry run shows.** Then the Website Director opens the first
   3-post week (21, 23 and 25 December) in `BLOG_CALENDAR.csv` and the blog goes
   live Monday, Wednesday and Friday. The 14-18 December week is the buffer.
6. **Check the social side.** Agent 013 checks the Metricool session, the 4
   channels and `Drive > 4. Final` before it schedules the first post.

The first 3-post week in the calendar is 21, 23 and 25 December 2026. The 14-18
December week is the buffer: review the dry run and fix the build. The places are
`TBD` until the Website Director picks them from the week's best Shorts. Do not
start a `TBD` row.

## What I did not do

- I did not push to GitHub. The private blog repo is not signed in.
- I did not schedule or publish a social post.
- I did not publish a blog post. The dry run is ready, not live.
- I downloaded one Envato test photo to prove access. I did not build the
  Pamukkale image set.
- I did not change the original `A.R.T_Agent_Handbook` folder or the QA v2 folder.
- I did not change the video prompts, the video chain or the live site.
- I did not add Matrix. It is not a fifth platform in the contract.
- I did not invent competitor numbers, search volume, affiliate links or licenses.

## One thing to watch

The live blog index says "one place from the channel each week" and `llms.txt` says
"one post a week." The Blogger changes both to "three posts a week" only after the
third post of the week is live. Do not claim the new schedule before it is true.
