$ErrorActionPreference='Stop'
$d='C:\Users\oegar\Downloads\ART OMNI AGENT PROMPTS'
function PatchTxt($p,$o,$n){
  $o=$o.Replace("`r`n","`n")
  $n=$n.Replace("`r`n","`n")
  $t=[IO.File]::ReadAllText($p).Replace("`r`n","`n")
  $c=([regex]::Matches($t,[regex]::Escape($o))).Count
  if($c -ne 1){ throw "FAIL $p count=$c" }
  [IO.File]::WriteAllText($p,$t.Replace($o,$n),(New-Object System.Text.UTF8Encoding($false)))
  Write-Output "OK $(Split-Path $p -Leaf) ($c)"
}

$o=@'
Blog repo: `art-blog` (local; publish as `omareg03/art-blog`). The old
`omareg03/art-picks` is retired. See `REPO_MOVE.md`.
'@
$n=@'
Blog repo: `art-blog` (local; publish as `omareg03/art-blog`). The old
`omareg03/art-picks` still builds the live site; retire it after the switch. See
`REPO_MOVE.md`.
'@
PatchTxt "$d\README_FIRST.md" $o $n

$o=@'
1. **Publish the new repo.** Sign in as `omareg03` on the PC. Run
   `gh repo create omareg03/art-blog --private --source=art-blog --remote=origin
   --push` from the workspace. Then point the Render service to `art-blog`. The
   blog cannot publish without this. See `REPO_MOVE.md`.
'@
$n=@'
1. **Publish the new repo.** Sign in as `omareg03` on the PC and follow
   `REPO_MOVE.md`. The repo must be on GitHub and granted to the Render GitHub app
   before the switch. The blog cannot publish without this.
'@
PatchTxt "$d\README_FIRST.md" $o $n

$o=@'
1. Confirm GitHub access. `gh auth status` must show the account, or the repo must
   clone with the project's `GITHUB_TOKEN`. If the repo returns 404 or asks for a
   password, stop and report `BLOCKED: GitHub access to omareg03/art-blog`.
2. Clone `omareg03/art-blog`. Read `build.py`, `README.md` and one existing post.
'@
$n=@'
1. Confirm GitHub access. `gh auth status` must show the account, or the repo must
   clone with the project's `GITHUB_TOKEN`. If the repo returns 404 or asks for a
   password, stop and report `BLOCKED: GitHub access to omareg03/art-blog`.
   Exception: for the local dry run only, work from the local `art-blog` folder and
   skip this check.
2. Clone `omareg03/art-blog`, or open the local `art-blog` folder for the dry run.
   Read `build.py`, `README.md` and one existing post.
'@
PatchTxt "$d\AGENT_010_BLOGGER.md" $o $n

$o=@'
5. Write down the exact fields the build expects. Use them. Do not create a second
   build system, a second template or a hand-written `dist` page.
'@
$n=@'
5. Write down the exact head fields and section order. Use them. Do not create a
   second build system, a second template or a hand-written `dist` page.
'@
PatchTxt "$d\AGENT_010_BLOGGER.md" $o $n

$o=@'
- 3-5 FAQs with direct answers. Only add `FAQPage` JSON-LD if the build supports it
  and the FAQ is visible on the page. Do not mark up hidden text.
'@
$n=@'
- 3-5 FAQs with direct answers. Only add `FAQPage` JSON-LD when the FAQ is visible
  on the page. Do not mark up hidden text.
'@
PatchTxt "$d\AGENT_010_BLOGGER.md" $o $n

$o=@'
- Use `rel="sponsored nofollow"` if the build supports it. Do not cloak, redirect
  or stuff cookies.
'@
$n=@'
- Use `rel="sponsored nofollow"` on the affiliate links. Do not cloak, redirect or
  stuff cookies.
'@
PatchTxt "$d\AGENT_010_BLOGGER.md" $o $n

$o=@'
2. Add the post source, the images and the build data. Do not commit the private
'@
$n=@'
2. Add the post page, the images, and the index, sitemap, llms and feed entries.
   Do not commit the private
'@
PatchTxt "$d\AGENT_010_BLOGGER.md" $o $n

$o=@'
- Set the `width` and `height` in the build data so the page does not shift.
'@
$n=@'
- Set the `width` and `height` attributes on the `img` tag so the page does not
  shift.
'@
PatchTxt "$d\AGENT_011_IMAGERY.md" $o $n

$o=@'
- `rel="sponsored nofollow"` on affiliate links if the build supports it. Never
  cloak a link, hide a redirect, stuff cookies or show a fake price.
'@
$n=@'
- `rel="sponsored nofollow"` on affiliate links. Never cloak a link, hide a
  redirect, stuff cookies or show a fake price.
'@
PatchTxt "$d\OMNI_CONTRACT.md" $o $n

PatchTxt "$d\REPO_MOVE.md" '- 59 tracked files, 6,355,607 bytes.' '- 59 tracked files. The 56 site files are 6,355,607 bytes.'

$o=@'
- `build.py` copies `site/` to `dist/` and fails if a required page, the sitemap
  or `llms.txt` is missing.
'@
$n=@'
- `build.py` copies `site/` to `dist/`. It finds every post folder and fails if a
  post is missing its JSON-LD, canonical, sitemap, `llms.txt` or feed entry.
'@
PatchTxt "$d\REPO_MOVE.md" $o $n

$o=@'
## Publish the repo

On the PC, sign in as `omareg03`, then run from the workspace root:

```
gh repo create omareg03/art-blog --private --source=art-blog --remote=origin --push
```

Do not put a token in a file or in chat.
'@
$n=@'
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
'@
PatchTxt "$d\REPO_MOVE.md" $o $n

$o=@'
1. Open the Render service `amazing-random-things`.
2. Settings → Build & Deploy. Change the repo to `omareg03/art-blog`, branch
   `main`. Keep build `python3 build.py` and publish `dist`.
3. Deploy. Wait for the build.
4. Check the 11 URLs, the 3 posts, the images, `sitemap.xml` and `llms.txt`.
5. Keep `art-picks` for 30 days, then archive it.
'@
$n=@'
1. Open the Render service `amazing-random-things`.
2. Grant the Render GitHub app access to `art-blog`: GitHub → Settings →
   Applications → Render → Repository access.
3. Settings → Build & Deploy. Change the repo to `omareg03/art-blog`, branch
   `main`. Keep build `python3 build.py` and publish `dist`.
4. Deploy. Wait for the build.
5. Check the 11 URLs, the 3 posts, the images, `sitemap.xml` and `llms.txt`.
6. Keep `art-picks` for 30 days, then archive it.
'@
PatchTxt "$d\REPO_MOVE.md" $o $n

$names=@('README_FIRST.md','AGENT_010_BLOGGER.md','AGENT_011_IMAGERY.md','OMNI_CONTRACT.md','REPO_MOVE.md')
Get-ChildItem $d -File | Where-Object { $names -contains $_.Name } | ForEach-Object { "$((Get-FileHash $_.FullName -Algorithm SHA256).Hash.ToLower())  $($_.Name)" }
