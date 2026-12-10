# DRY RUN — one Pamukkale blog post

This is the first test of the three support agents. It is **local only**. Do not
publish it. The owner reviews the sample before the first live post.

## Why Pamukkale

- The research pack already exists:
  `A.R.T_Agent_Handbook_QA_v2/handbook/working/RESEARCH_pamukkale.md`.
- The place is visual and specific: white travertine terraces, blue pools, the
  ancient city of Hierapolis.
- The 400,000-year claim is out of the pack. The post must say the terraces are
  travertine and still growing, with the source.
- The Short is the 10 December 2026 slot. If it is not live when the dry run starts,
  the local preview uses the planned Short URL and marks the `VideoObject` fields
  `PENDING`. This is allowed for the local preview only. A live post never links to
  a 404.

## What the dry run proves

1. The Blogger can read the repo, use the existing build, and produce a post with
   the site's real schema.
2. The Imagery agent can find 3-5 real Envato images of the exact place, with the
   license and alt text.
3. The post is a guide, not a transcript, and it links the Short and the affiliate
   picks.
4. The build, the schema, the sitemap and `llms.txt` still pass.
5. The site's "no cookies, no tracking" statement stays true.
6. The owner can read the post and decide whether the quality is good enough for
   three posts a week.

## Inputs

- The Pamukkale research pack.
- The Pamukkale Short URL and public metadata.
- The Envato Elements account on the PC.
- The blog repo `omareg03/art-blog` and GitHub access, or the local `art-blog`
  folder until the repo is published.
- The site's existing Amazon picks and the disclosure.
- `BLOG_CALENDAR.csv` row `2026-12-11 / DRY RUN / pamukkale`.
- `IMAGE_LOG.csv`.
- `BLOG_BRIEF_TEMPLATE.md`.

## Steps

1. **Blogger — brief.** Fill `BLOG_BRIEF_pamukkale.md` from the template. Name the
   hero, 3-4 inline images, the exact feature for each, the section, the alt draft,
   the caption draft and the reject list. Save it in the working folder.
2. **Imagery — images.** Search Envato Elements for the exact features. Pick 3-5
   real images. Reject any wrong place. Make the 1600 WebP and 1200 JPEG files in
   `img/pamukkale/`. Fill `IMAGE_LOG.csv`. Report the asset IDs, license and place
   check.
3. **Blogger — draft.** Read the research pack and the image log. Write 1,000-1,500
   words, 8-10 H2s, one table, one short itinerary, 3-5 FAQs, 3-5 sources and 2-3
   internal links. Add the Short link, the picks section and the disclosure. Use the
   real image alt text and captions.
4. **Blogger — build.** Run `python3 build.py`. Serve `dist` locally. Open
   `/blog/pamukkale/`. Check the page and the head.
5. **Blogger — check.** Use the 20-point self-check in `AGENT_010_BLOGGER.md`.
   Check the schema, the canonical, the OG tags, the sitemap and `llms.txt`.
6. **Owner — review.** Read the local page. Check the place, the facts, the images,
   the tone, the affiliate block and the sources. Say PASS or FAIL with notes.
7. **Website Director — record.** If PASS, the Blogger can repeat the pattern for
   the first
   live week. If FAIL, the Website Director records the reason in
   `OMNI_FAIL_LOG.csv` and
   the Blogger fixes it before any live post.

## Pass conditions

- The place in the title, the H1, the Short and the images is the same: Pamukkale,
  Turkey.
- The 400,000-year claim is not in the post. The travertine/still-growing fact has
  a source.
- 3-5 real Envato images; every image is the right place; every `IMAGE_LOG` row has
  the asset ID, contributor, license and date.
- 1,000-1,500 words; 8-10 H2s; 3-5 sources; 2-3 internal links; one table; one
  itinerary; 3-5 FAQs.
- The Short link works, or the local preview marks it `PENDING`. A live post must
  have a working link. The `VideoObject` has the real title, thumbnail, upload date
  and URL when the Short is live.
- The "Picks for Pamukkale" block uses at least one existing site product link:
  the Turkey guidebook or the packable daypack at `/#izmir-ferry`, or the universal
  adapter at `/#eiffel-tower`. The disclosure is visible. No fake ASIN or price.
- The built page has `BlogPosting`, `BreadcrumbList`, `VideoObject`, `ImageObject`,
  canonical, OG and Twitter.
- The sitemap and `llms.txt` include the post.
- The page has no cookies, no tracking, no analytics and no standard YouTube
  iframe.
- The blog index says "one place a week" until the third live post. The dry run
  does not change the live site.

## Fail conditions

- A wrong-place image.
- A missing license or asset ID.
- A fake fact, a fake ASIN, a fake price or a fake search volume.
- A copied competitor title, script, image or thumbnail.
- A standard YouTube iframe that breaks the no-cookie statement.
- A schema error, a missing canonical, a missing OG tag, or a post missing from the
  sitemap or `llms.txt`.
- A build failure or a 404 Short link.

## Output

- `BLOG_BRIEF_pamukkale.md`
- `img/pamukkale/*-1600.webp` and `*-1200.jpg`
- `IMAGE_LOG.csv` rows
- The local post source and the `dist` preview
- A one-page PASS/FAIL note for the owner
- `OMNI_FAIL_LOG.csv` rows if the dry run fails

## What happens after PASS

The Website Director fills the first live week in `BLOG_CALENDAR.csv` (21, 23 and 25
December). The 14-18 December week is the buffer. The Blogger publishes Monday,
Wednesday and Friday at 9:00 AM ET. The first live post is the first real test, not
the dry run.
