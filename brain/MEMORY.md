# MEMORY — durable verified facts

Facts that stay true for more than one task. Each one needs a source or a date. No guesses, no plans, no opinions.
A fact about the outside world expires after 30 days. Check it again before you rely on it.
This file is in a public repo: no secrets, no private personal data, no customer details.

| ID | Fact | Source | Checked | Expires |
|---|---|---|---|---|
| M-001 | The default branch is `main`. | `git branch -r` shows `origin/HEAD -> origin/main`. | 2026-12-10 | no |
| M-002 | The code licence is MIT. Model weights are not covered and have their own licences. | `LICENSE`, plus `README.md` § Licence. | 2026-12-10 | no |
| M-003 | Before the EAP-001 branch there was no `command/` folder and no `CLAUDE.md`. The only agent rules were the travel-video section in `AGENTS.md`. | `git ls-tree main` on the repo root. | 2026-12-10 | no |
| M-004 | The offline selftest passes: 26 of 26 checks, mock models with real FFmpeg. | `python -m scripts.video_pipeline.cli selftest`. | 2026-12-10 | 30 days |
| M-005 | The unit and integration suite has 44 tests and all pass. `README.md` says 34, so that line is out of date. | `python -m pytest tests`. | 2026-12-10 | 30 days |
| M-006 | On a machine with no fonts installed (a bare Linux container, for example), the caption test `test_burned_captions_are_legible_mid_cue` fails because libass draws nothing. It passes once a font is installed and `FONTCONFIG_FILE` points at a fontconfig file that lists it. A normal desktop is not affected. | Same test, run with and without a fontconfig file and DejaVu Sans. | 2026-12-10 | 30 days |
| M-007 | In the Freebuff cloud workspace, `ffmpeg` is not on `PATH`, and `imageio-ffmpeg`'s static build has no libass and no ffprobe. A static FFmpeg 7.0.2 build with libass works when placed on `PATH`. | `command -v ffmpeg` returns nothing; `ffmpeg -buildconf` on the static build. | 2026-12-10 | 30 days |
| M-008 | The agent order is Omar (commander), Claude (lead builder), FreeBuff (second builder and continuity), Duet (backup), Everest (sidelines and verification). | Omar's build instruction for this pack, 2026-12-10. | 2026-12-10 | no |
| M-009 | **Duet = Claude Duet**, a beta agent in the Claude family, running alongside Claude Code on other Claude models. It **may write files**, because it is Claude. | Omar, 2026-12-10, verbatim: "Duet is a beta agent with Claude so it's Claude Duet, Claude Code, and the different models they use Opus 5.5 and so on." and "Duet can make changes is part of Claude, everything in claude is allow to write." Model names are his; they were not checked against a vendor page. | 2026-12-10 | no |
| M-010 | Of the 7 reference repos, 6 are MIT. `anthropics/skills` returns no licence from the GitHub API, so its text is all rights reserved; use the pattern only. | GitHub licence API, one call per repo. | 2026-12-10 | 30 days |
| M-011 | The repo ignores render output: `projects/*/renders`, `clips`, `audio`, `state.db` and `.env` are in `.gitignore`. A film is an artefact, not a git object. | `.gitignore` on `main`. | 2026-12-10 | no |
| M-012 | **A.R.T. = Amazing Random Things**, the faceless travel channel. It publishes **Shorts now; long-form videos are planned**. Shorts are the focus only while the channel grows. The Shorts pipeline lives on `arena/9f3a87e9-agent-best-ai-for-automation` (tip `167a9a5`, 2026-12-07) and on `freebuff/3c6dd83711fd7575c88b96b5`; it is **not** on `main`. | Omar, 2026-12-10: "A.R.T will have long videos too, is not only shorts"; plus `scripts/shorts/README.md` and `docs/art/ART_HANDOFF.md` on that branch. | 2026-12-10 | 30 days |
| M-013 | A.R.T. master spec: 1080×1920, 30 fps, 20–25 s, 4–5 clips, cuts on the beat every 2–3 s, 0.36 s crossfades, strongest shot first, last shot loops to the opening frame. | `scripts/shorts/README.md`; `docs/art/ART_HANDOFF.md` rule 2. | 2026-12-10 | 30 days |
| M-014 | A.R.T. text and brand rules: captions burned in, centred 35–40 % down, white bold with black outline and no box; logo is the pinned `art_logo.png` only, top-right, 140 px at 72 % opacity, Shorts only, never re-created; hashtags: YouTube 3–9 (owner rule is 7–9), TikTok and Instagram 5 or fewer, Facebook 3–5, `#AmazingRandomThings` first in every set. **Corrected 2026-12-11:** the logo line is stale. Omar's current Shorts rule: the round A.R.T. logo bottom-left, about 60 px in, bottom edge near y 1380, about 9 % of the width, 60–70 % opacity; no logo on long videos. YouTube hashtags 7–9 with `#AmazingRandomThings` first. The CHAT 4 publisher prompt still says 3 YouTube hashtags: that line conflicts and needs Omar. | `docs/art/ART_HANDOFF.md` rules 3, 4 and 6; per-platform limits in `scripts/shorts/platform_doc.py`. Correction: Omar's A.R.T. rules for Claude Code on the PC, read 2026-12-11. | 2026-12-11 | 30 days |
| M-015 | A.R.T. upload settings: playlist set, not made for kids, no age restriction, no paid promotion. AI content disclosure is on for AI-built video and off for real footage. | `docs/art/ART_HANDOFF.md` rules 9 and 10. | 2026-12-10 | 30 days |
| M-016 | **Resolved 2026-12-10. Everest is view only:** no writes, no posts, no scheduling. The older `docs/art/ART_HANDOFF.md` on the arena branch says Everest does Metricool scheduling; that line is superseded for agent permissions. Omar's reason: he does not control Everest's models, so he cannot vouch for them. | Omar, 2026-12-10: "Set Everest to view only, I cannot control his models so I don't know about him." The superseded line is in that branch file. | 2026-12-10 | no |
| M-017 | The review of the two open `claude/*` branches is in `HANDOFF.md` H-003 (2026-12-10). The standing decision: do **not** merge `claude/zealous-ride-ulbyfk`; it adds an unused npm package to a Python-only repo. | `HANDOFF.md` H-003. | 2026-12-10 | no |
| M-018 | **Fable** is a model Omar wants to try later, for top-end delivery and production work. It is not an agent in this pack and has no role here yet. | Omar, 2026-12-10: "Fable ... the model for ultra ultra performance delivery and production." | 2026-12-10 | 30 days |
| M-019 | **Resolved 2026-12-10. The Arena builder is view only:** no writes, commits, pushes or deletes on `arena/*` or anywhere else. The family rule covers it; there is no exception. | Omar, 2026-12-10: "Confirm arena to view only, no write." | 2026-12-10 | no |
| M-020 | **Omar approved one merge from `claude/*` on 2026-12-10:** `claude/happy-johnson-smwddy`, which changes only `AI_TOOL_REGISTRY.md` and `registry/tools.json`. Merge commit `44682cb` is on `main` in the build clone and is not pushed. `claude/zealous-ride-ulbyfk` stays unmerged (M-017). | Omar, 2026-12-10: "Two claude branches can be merged the safe one." Merge `44682cb` in this clone, registry gate PASS, tests pass. | 2026-12-10 | no |

A test timing is not a fact. It changes per machine and per run. Record the pass count, not the seconds.

## How to add a fact

1. It must be checkable by someone else. "Claude said so" is not a source.
2. Write the exact source: a file and line, a command, a URL, or a dated message from Omar.
3. Put the date you checked it. Put an expiry if the world can change it.
4. If it later proves wrong, do not delete the row. Change the fact, add "corrected 2026-…" and the new source.
