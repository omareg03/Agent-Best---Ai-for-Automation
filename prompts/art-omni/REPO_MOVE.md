# MOVE TO THE NEW BLOG REPO — `art-blog`

Decided: 10 December 2026.

The old blog repo `omareg03/art-picks` is private and the PC cannot read it. The
owner approved a new repo, separate from the other agent repos. The new repo is
`art-blog`. It is local now. It is not on GitHub yet.

## What exists now

- Folder: `art-blog/` in the chat workspace.
- 59 tracked files. The 56 site files are 6,355,607 bytes.
- `site/` holds the live site byte for byte: the home page, the blog index, the 3
  posts, the about page, the feed, the sitemap, `llms.txt`, `robots.txt`,
  `style.css`, the fonts and every image.
- `build.py` copies `site/` to `dist/`. It finds every post folder and fails if a
  post is missing its JSON-LD, canonical, sitemap, `llms.txt` or feed entry.
- Check passed: 56 files in `dist/`; 11 URLs return the same bytes as the live
  site; the Rio post has `BlogPosting`, `BreadcrumbList`, `ImageObject`,
  `VideoObject`, canonical, OG and Twitter.
- First commit: `Add the A.R.T. site source and build`.

## Publish the repo

The repo is in this workspace. `gh` is not installed here, and the PC does not have
the folder yet. Use one of these two paths.

**Path A — this workspace.** Add `GITHUB_TOKEN` to this chat's project secrets,
with Contents read/write and permission to create a repo. Then create the repo
through the GitHub API and push `art-blog` with the token in memory. Reset the
remote URL after the push. Never save the token.

**Path B — the PC.** Sign in as `omareg03` on the PC. Copy the `art-blog` folder to
the PC first, then run inside the folder:

```
gh repo create omareg03/art-blog --private --source=. --remote=origin --push
```

Do not run `--source=.` from the workspace root. That would create a repo for the
whole chat folder, not the site. Do not put a token in a file or in chat.

## Point Render to the new repo

The live URL must stay `https://amazing-random-things.onrender.com`.

1. Open the Render service `amazing-random-things`.
2. Grant the Render GitHub app access to `art-blog`: GitHub → Settings →
   Applications → Render → Repository access.
3. Settings → Build & Deploy. Change the repo to `omareg03/art-blog`, branch
   `main`. Keep build `python3 build.py` and publish `dist`.
4. Deploy. Wait for the build.
5. Check the 11 URLs, the 3 posts, the images, `sitemap.xml` and `llms.txt`.
6. Keep `art-picks` for 30 days, then archive it.

Do not switch Render before the first push. The live site still builds from
`art-picks` until the switch. A commit to `art-blog` does nothing until then.

## What changes for the Blogger

The new repo has no template engine and no content folder. Each post is one folder
with an `index.html`:

```
site/blog/<slug>/index.html
site/img/<slug>/*-1600.webp
site/img/<slug>/*-1200.jpg
```

To add a post:

1. Copy an existing post folder to `site/blog/<slug>/`.
2. Replace the title, description, H1, body, JSON-LD, canonical, OG and Twitter
   values. Keep the same structure.
3. Add the images under `site/img/<slug>/`.
4. Add the post to `site/blog/index.html`, `site/sitemap.xml`, `site/llms.txt` and
   `site/blog/feed.xml`.
5. Run `python3 build.py`. Serve `dist/` and check the page, the head, the images
   and the links.
6. Commit and push to `main` only after the Render switch.

Do not create a second build system. Do not edit `dist/` by hand. The site rules
stay the same: no cookies, no tracking, no standard YouTube iframe, the Amazon tag
`purefileconve-20`, the visible disclosure, real Envato images only.

## Until the switch

The dry run can work from the local `art-blog` folder. It cannot publish. The
Blogger reports `BLOCKED: GitHub access to omareg03/art-blog` while the repo is not
on GitHub.
