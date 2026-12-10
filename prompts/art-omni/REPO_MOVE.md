# THE BLOG REPO — ONE SOURCE, NO MOVE

Checked: 10 December 2026.

## The decision

The blog has one source: `omareg03/art-picks` (private, branch `main`).
Render already builds the live site from it.
There is no move and no second repo.
Do not point Render to another repo.

## What I checked on the PC

- `gh auth status`: signed in as `omareg03`, from the keyring. Scopes: `repo`,
  `workflow`, `gist`, `read:org`.
- `gh repo view omareg03/art-picks`: private, default branch `main`.
- The repo tree has 70 entries (61 files and 9 folders). The files include
  `build.py`, `content/posts/*.md` (3 posts and a template),
  `content/products.json`, `static/` (fonts, images, CSS, icons), `README.md`
  and `.gitignore`.
- `gh repo clone omareg03/art-picks` works on the PC. The clone is at
  `C:\Users\oegar\art-picks`.
- `python build.py` passes: 6 pages, 24 live product links, 3 posts, 8 place
  photos. `dist/` has 64 files.
- The live site matches the build: home, blog index, about, the 3 posts,
  `llms.txt` and `blog/feed.xml` have the same text as
  `https://amazing-random-things.onrender.com`. On Windows the build writes CRLF,
  so the file hashes differ. The text is the same.
- `sitemap.xml` uses the build date in `lastmod`, so it changes on every build.
  Compare the URLs, not the file hash.

## Render

- Service: `amazing-random-things`, static site, id `srv-dc7pqml9fdbs73bvqp20`.
- Repo: `omareg03/art-picks`, branch `main`, auto-deploy on commit.
- Build: `python3 build.py`. Publish: `dist`.
- URL: `https://amazing-random-things.onrender.com`.

Do not change these settings.

## The empty `art-blog` repo

`omareg03/art-blog` is private and empty.
It is not a source. Do not push the site to it. Delete it or leave it.

## Add a post

1. Copy `content/posts/_template.md` to `content/posts/YYYY-MM-DD-slug.md`.
2. Fill the front matter. The description is 135 to 155 characters. Photo alt
   text is 45 to 65 characters. Every photo needs a caption of 135 to 155
   characters.
3. Put the photos in `static/img/<place>/`: `-800.webp`, `-1600.webp`, and a
   `-1200.jpg` for the first photo.
4. Run `python3 build.py`. Serve `dist/` and check the page.
5. Commit to `main`. Render deploys.

Do not edit `dist/`. Do not create a second build system.
The site rules stay the same: no cookies, no tracking, no standard YouTube
iframe, Amazon tag `purefileconve-20`, a visible disclosure, and real Envato
images only.