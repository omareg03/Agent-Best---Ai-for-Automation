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
| M-006 | A machine with no fonts fails the caption test `test_burned_captions_are_legible_mid_cue`: libass draws nothing. It passes once a font is installed and `FONTCONFIG_FILE` points at a fontconfig file that lists it. | Same test, run with and without `/tmp/fonts/fonts.conf` and DejaVu Sans. | 2026-12-10 | 30 days |
| M-007 | In the Freebuff cloud workspace, `ffmpeg` is not on `PATH`, and `imageio-ffmpeg`'s static build has no libass and no ffprobe. A static FFmpeg 7.0.2 build with libass works when placed on `PATH`. | `command -v ffmpeg` returns nothing; `ffmpeg -buildconf` on the static build. | 2026-12-10 | 30 days |
| M-008 | The agent order is Omar (commander), Claude (lead builder), FreeBuff (second builder and continuity), Duet (backup), Everest (sidelines and verification). | Omar's build instruction for this pack, 2026-12-10. | 2026-12-10 | no |
| M-009 | Duet's exact role is **unconfirmed**. Until Omar confirms it, Duet is read-only. | Omar's build instruction, 2026-12-10: "exact role to be confirmed by Omar". | 2026-12-10 | no |
| M-010 | Of the 7 reference repos, 6 are MIT. `anthropics/skills` returns no licence from the GitHub API, so its text is all rights reserved; use the pattern only. | GitHub licence API, one call per repo. | 2026-12-10 | 30 days |
| M-011 | The repo ignores render output: `projects/*/renders`, `clips`, `audio`, `state.db` and `.env` are in `.gitignore`. A film is an artefact, not a git object. | `.gitignore` on `main`. | 2026-12-10 | no |

A test timing is not a fact. It changes per machine and per run. Record the pass count, not the seconds.

## How to add a fact

1. It must be checkable by someone else. "Claude said so" is not a source.
2. Write the exact source: a file and line, a command, a URL, or a dated message from Omar.
3. Put the date you checked it. Put an expiry if the world can change it.
4. If it later proves wrong, do not delete the row. Change the fact, add "corrected 2026-…" and the new source.
