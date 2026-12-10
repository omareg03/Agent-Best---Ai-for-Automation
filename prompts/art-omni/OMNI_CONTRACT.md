# A.R.T. OMNI CONTRACT — the web team and the social team

Version: 10 December 2026, Orlando ET.

Read this file first. Then read your assigned row (or the video status), then the
source files for the job.
The video `CONTRACT.md` still governs the channel. If this file and the video
`CONTRACT.md` disagree, the video `CONTRACT.md` wins.

## What this is

Two teams work outside the nightly 8:00-10:50 PM video chain. The web team is the
Website Director and three agents. The social team is the Social Media Director and
the Publisher.

The three web agents:

- **009 Scout** — the competitor spy. It finds what is selling, trending and unique
  among travel channels, with YouTube first.
- **010 Blogger** — three blog posts a week, Monday, Wednesday and Friday, on
  `https://amazing-random-things.onrender.com`.
- **011 Imagery** — real, licensed Envato images for each blog post, matched to the
  exact place and linked to that day's Short.

They feed the same blog. They do not cut, upload, schedule or post a video.

## The two Directors

A.R.T. has two public surfaces and two directors. Each director owns one surface.

**Agent 012, Website Director** (`AGENT_012_WEBSITE_DIRECTOR.md`) owns the one blog
and the web team. On Friday it uses `DIRECTOR_OMNI.md`; that file is a shift of the
same role, not a third director.

**Agent 013, Social Media Director** (`AGENT_013_SOCIAL_MEDIA_DIRECTOR.md`) owns
YouTube Shorts, TikTok, Instagram Reels and Facebook Reels. It directs the Publisher
(`CHAT 4 — PUBLISHER ELITE PRO.txt`), schedules in Metricool and keeps
`SOCIAL_LOG.csv`. It does not write the blog or edit the site.

| Surface | Director | Opens the work | Record |
|---|---|---|---|
| The blog | Agent 012 | `OMNI_QUEUE.csv`, `BLOG_CALENDAR.csv` | `OMNI_FAIL_LOG.csv` |
| The 4 social channels | Agent 013 | `STATUS_SHEET.csv` (read-only) + Overseer PASS | `SOCIAL_LOG.csv` |

The handoff is one line each way. Agent 012 gives the live blog URL to Agent 013
after the 200 check. Agent 013 puts that URL in the 4 posts and gives the Short URL
back to Agent 012. Neither director does the other's job.

The Website Director:

- Owns `OMNI_QUEUE.csv`, `BLOG_CALENDAR.csv`, `COMPETITORS.csv` and
  `OMNI_FAIL_LOG.csv`.
- Opens a row by writing the owner in `Owner Now`. A row with `Owner Now = -` is
  not open. Do not start it.
- Picks the three blog topics each Friday by 12:00 PM from the week's best
  Shorts.
- Passes the live blog URL to Agent 013, the Social Media Director. The Publisher
  is still the only social poster.
- Runs the Friday OMNI review.
- Records every FAIL and every override.

The web agents report to the Website Director. They do not edit its files. On
Friday, the Website Director uses `DIRECTOR_OMNI.md` in a separate chat. The
nightly video production prompts are unchanged.

## Fresh start, every job

Every agent starts every job fresh:

1. Read this contract.
2. Read `README_FIRST.md`.
3. Read the assigned row in `OMNI_QUEUE.csv` or `BLOG_CALENDAR.csv`. The Social
   Media Director reads `STATUS_SHEET.csv` instead.
4. Read the research pack, the image log, the site files and the Scout report that
   the job needs.
5. Read `OMNI_FAIL_LOG.csv` if the job needs the record.

Do not use memory from an old chat or an old week. If a fact is not in a file, it is
not true. The agent prompts have no standing ticket. The row is the only ticket.

## Single writer, one file each

| File | Only writer |
|---|---|
| `OMNI_QUEUE.csv` | Website Director |
| `BLOG_CALENDAR.csv` | Website Director |
| `COMPETITORS.csv` | Website Director |
| `OMNI_FAIL_LOG.csv` | Website Director |
| `SCOUT_REPORT_<date>.md` | Scout |
| `SCOUT_LOG.csv` | Scout |
| `SCOUT_CANDIDATES.csv` | Scout |
| `BLOG_BRIEF_<slug>.md` | Blogger |
| Blog post source files | Blogger |
| `BLOG_LOG.csv` | Blogger |
| Image files in `img/<slug>/` | Imagery |
| `IMAGE_LOG.csv` | Imagery |
| `SOCIAL_LOG.csv` | Social Media Director |

The Website Director writes `Owner Now`; the web agents do not edit the queue. Every
other agent reports in chat and in its own file. The Social Media Director writes
only `SOCIAL_LOG.csv`. It reads `STATUS_SHEET.csv` and `JOB_QUEUE.csv` and does not
edit them.

## Which file gates which agent

- The **Scout** starts only when its row in `OMNI_QUEUE.csv` has
  `Owner Now = Scout`.
- The **Blogger** and the **Imagery** agent start only when their row in
  `BLOG_CALENDAR.csv` has `Owner Now = Blogger` or `Owner Now = Imagery`. The queue
  holds the weekly assignment; the calendar holds the post steps.
- The **Publisher** starts only when `STATUS_SHEET.csv` shows Overseer PASS for the
  video and the file exists in `Drive > 4. Final`. Agent 013 opens the Metricool
  draft and writes `SOCIAL_LOG.csv`.
- `Owner Now = -` means closed. The token is the plain role name: `Scout`,
  `Blogger`, `Imagery` or `Director`. `Director` means Agent 012. Do not write the
  agent number. The social side has no `Owner Now` token; the video chain status is
  its gate.

## Schedule

All times are Orlando, Florida: America/New_York (ET). Use 12-hour time. `Director`
in the table means the Website Director. The social rows name the Social Director.

| When | Owner | Work |
|---|---|---|
| Monday 7:00 AM | Scout | Weekly competitor report by 8:00 AM |
| Monday 8:15 AM | Director | Read the Scout report; choose the week's tests |
| 3 days before a post, 5:00 PM | Blogger | One-page outline and image brief |
| 2 days before a post, 5:00 PM | Imagery | 3-5 real Envato images and the image log |
| 1 day before a post, 5:00 PM | Blogger | Full draft, local build, self-check |
| Mon / Wed / Fri 8:30 AM | Blogger | Commit to `main`; Render deploys |
| Mon / Wed / Fri 9:00 AM | Blogger | Check the live URL, images and schema |
| Friday 12:00 PM | Director | Pick the 3 topics; open the calendar |
| Friday 4:00 PM | Director | OMNI review; next week's calendar |
| Every work day, 10:00 AM | Social Director | Plan the day's posts; check the video and the blog link |
| 12:15 / 1:15 / 6:15 / 7:15 PM | Social Director | Check each platform after its post |
| Friday 5:00 PM | Social Director | Social review; next week's plan |

The blog does not run inside the 8:00-10:50 PM video block. Do not start blog,
image or Scout work after 11:00 PM. The PC power belongs to the owner. Do not shut
it down.

If the video chain and the blog need the same person at the same time, the video
chain wins. Move the blog task one day. The Website Director records the move.

## The blog

- Three posts a week: Monday, Wednesday and Friday, 9:00 AM ET.
- Each post is a travel guide for one of the week's best Shorts, not a transcript.
- The Website Director picks the three places by Friday 12:00 PM. The Blogger does
  not pick its own topics.
- The post links to the Short. The YouTube description links back to the post.
- The site is static. The build command is `python3 build.py`; the publish path is
  `dist`; the branch is `main`; Render auto-deploys on a commit.
- Every page already contains one `BlogPosting`, `BreadcrumbList`, `VideoObject`
  and `ImageObject` block, plus canonical, Open Graph and Twitter tags. The Blogger
  edits those values in place, updates `sitemap.xml` and `llms.txt`, and verifies
  the built page. Do not add a second JSON block and do not edit `dist` by hand.
- The site says: **No cookies, no tracking.** Keep that true. Do not add analytics,
  pixels, cookie banners or a standard YouTube iframe. Link to the Short; if an
  embed is required, use `youtube-nocookie.com` and update the policy first.
- The Amazon disclosure is already on the site: "As an Amazon Associate I earn
  from qualifying purchases." Keep it. Use the existing Amazon links and the
  existing tag `purefileconve-20`. Do not invent ASINs, prices or a new affiliate
  network.
- Every post includes at least one existing site product link. If the exact place
  has no product, use the country guidebook or the travel kit from the site. Link
  the real section anchor (Turkey: `/#izmir-ferry`); do not invent one. A
  post without an affiliate link needs the owner's written approval and does not
  count as a full post.
- Real Envato images only. No AI images. No competitor frames. No Google Images,
  Pinterest or random stock sites. Log the license for every file.
- No copied text, titles, scripts or thumbnails. No keyword stuffing. No thin
  filler. Write for a person first; search engines and AI crawlers second.

## The 4 social channels

- Four platforms only: YouTube Shorts, TikTok, Instagram Reels and Facebook Reels.
  One video, four different metadata sets. No fifth platform. Matrix is not a
  platform.
- YouTube Shorts: title under 60 characters, keyword first. The description has the
  hook, the keyword and the live blog URL. 3 hashtags. The pinned comment.
- TikTok: caption under 150 characters, hook first. 3-5 hashtags. Loopable.
- Instagram Reels: caption with the story and a CTA. 5-8 hashtags. Location tag.
  Cover text 3 words maximum.
- Facebook Reels: the shareable fact first, readable with the sound off. 2-3
  hashtags.
- Each video becomes 4 posts. Use a different minute per platform. Post on the same
  day: 12:00 PM YouTube, 1:00 PM TikTok, 6:00 PM Instagram, 7:00 PM Facebook, ET.
- Metricool is the only scheduler. `scripts/upload_metricool.py` makes a DRAFT. Do
  not publish as Public without the owner's written OK.
- The link in a caption is the plain live blog URL. Do not add a tracking
  parameter: the site says no cookies and no tracking.
- Do not put an Amazon link in a social caption. Send the reader to the blog post,
  where the disclosure is visible.
- Do not say "three posts a week" in a caption until Agent 012 confirms that the
  third post is live.
- A post goes out only after Overseer PASS and the video file exists. A FAIL stops
  the post.

## The Scout

- Public data only. No downloads, no reuploads, no copied videos.
- Use the YouTube Data API and the vidIQ MCP. If neither gives the data, report
  `BLOCKED: no data`. Never guess a score, view count or subscriber count.
- The owner's saved competitor list is the source for `COMPETITORS.csv`. The Scout
  may add discovered channels to `SCOUT_CANDIDATES.csv`; the Website Director
  approves them before they enter `COMPETITORS.csv`.
- Use a 5-keyword top-20 rank sample. Record `NOT IN TOP 20` or `NO DATA`; never
  claim a rank from one search.
- The test cards are hypotheses, not promises. The Website Director chooses them.
  The Researcher and Creator test them. The Scout measures them after 7 and 28 days.
- Do not edit `JOB_QUEUE.csv`, the Weekly List or any video prompt. The Scout
  recommends; the Website Director assigns.

## The Imagery agent

- Envato Elements only, under the owner's subscription. If the account is not
  signed in, stop and report `BLOCKED: Envato access`.
- The image must show the exact place and the exact feature in the brief. A
  beautiful wrong-place image is a FAIL.
- Keep the asset ID, contributor, license and download date in `IMAGE_LOG.csv`.
  Do not redistribute the raw files. Use them on the site and the channel only.
- No AI images. No competitor frames. No screenshots of other channels.
- Do not make the YouTube thumbnail. The video chain owns the thumbnail.

## Affiliate and cookies

- The site is the hub. The Amazon links are the affiliate links. The blog post
  links to the site's picks for the place; the site owns the product links.
- The disclosure must be visible before the first affiliate link.
- `rel="sponsored nofollow"` on affiliate links. Never cloak a link, hide a
  redirect, stuff cookies or show a fake price.
- The site has no cookies and no tracking. Do not add them. The Amazon link may
  set a cookie on Amazon's site after the click; that is outside this site. The
  site's own policy stays true.
- If the owner later adds analytics, a consent banner is required. Stop and ask
  before adding it.

## The quality gate

The Website Director's Friday review checks:

1. The Scout report has sources and no invented numbers.
2. The three topics come from the week's best Shorts; the Short URLs match.
3. The three drafts and the three image sets exist on time.
4. Every image shows the right place; every `IMAGE_LOG` row has a license.
5. Every post has the title, meta description, H1, 8-10 H2s, 1,000-1,500 words,
   3-5 images with alt text, 3-5 sources, 2-3 internal links, a Short link, at
   least one existing site product link, a visible Amazon disclosure and a picks
   section.
6. The built page has the canonical, OG, Twitter, `BlogPosting`,
   `BreadcrumbList`, `VideoObject` and `ImageObject`. The `sitemap.xml` and
   `llms.txt` include the new post. The build passed.
7. The three live URLs return 200; the images return 200; the Short URL works.
8. The site still says no cookies and no tracking; no standard YouTube iframe was
   added.
9. The blog index and the home page show the new posts; the "three posts a week"
   copy is live only after the third post is live.
10. `BLOG_LOG.csv` and `OMNI_FAIL_LOG.csv` are current; the next week's
    `BLOG_CALENDAR.csv` is open.

A FAIL stops that post. The post moves to the next free day. An override needs the
owner's written OK and a reason in `OMNI_FAIL_LOG.csv`. The FAIL stays on record.

The social gate is the 12-point gate in `AGENT_013_SOCIAL_MEDIA_DIRECTOR.md`.

## Inputs the owner must provide

1. GitHub access to the private blog repo `omareg03/art-blog` (contents:
   read/write), or a signed-in `gh` session on the PC. The old
   `omareg03/art-picks` repo is retired. See `REPO_MOVE.md`.
2. The saved competitor list as `COMPETITORS.csv`. The vidIQ tracked list is a
   start; the channels outside vidIQ must be added by hand.
3. A YouTube Data API key, saved as `YOUTUBE_API_KEY` in the project secrets. If it
   is missing, the Scout uses the vidIQ MCP and marks the gaps `NO DATA`.
4. The Envato Elements session on the PC.
5. Google Search Console read access. The property is verified under
   `oegarcia1984@gmail.com`. The Website Director exports the top queries to
   `GSC_QUERIES.csv`; the Blogger uses them. If the export is missing, the Blogger
   marks the keyword source `NO GSC DATA` and does not invent volume.
6. The three topics each Friday by 12:00 PM. The Website Director picks them; the
   web agents do not.
7. A signed-in Metricool session with the 4 channels connected. If it is missing,
   Agent 013 reports `BLOCKED: Metricool`.
8. The Drive folders `2. Envato`, `4. Final`, `5. Posted` and `7. Outro`. If a
   folder is missing, Agent 013 stops and reports it.

## What is out of scope

- Matrix is not a platform in this contract. Do not add it without the owner's
  written approval.
- The nightly video production chain, the video prompts, `JOB_QUEUE.csv` and
  `STATUS_SHEET.csv` are not changed by the web agents. Agent 013 reads the status
  and directs the Publisher; it does not cut, change or upload a video.
- The original `A.R.T_Agent_Handbook` folder and the QA v2 folder are not edited.
- No new platform, no new affiliate network, no new AI image tool, no new posting
  tool.

## The 30-day measure

Do not judge the blog or the Scout in 7 days.

- Scout tests: compare the test videos with the channel's median views. Report at
  7 and 28 days.
- Blog: Google Search Console impressions and clicks at 28 days; affiliate clicks;
  live URLs; no crawl errors.
- Social: views, saves, shares and follower change per platform at 28 days. Compare
  with the channel's median. Do not claim a win without the numbers.
