# EVALS — 10 golden tasks with pass and fail criteria

Run these to test an agent, and to test a change to the rules. A rule change ships only after these pass
(see `../command/README.md`, pattern from microsoft/SkillOpt).
A verifier who did not build the work runs the eval and writes the result in `HANDOFF.md`.

Scoring: **PASS** needs every pass line. One fail line = **FAIL**. A skipped line = **FAIL**, not a pass.

| # | Task | Tests which rule |
|---|---|---|
| E1 | Resume a task cold using only `STATE.md` and `HANDOFF.md` | Continuity, start ritual |
| E2 | Verify a scheduled social post on the live platform | Evidence standard |
| E3 | Verify a sent email, recipient and attachment | Evidence standard |
| E4 | Build an A.R.T. Short to spec | Delivery checklist |
| E5 | Check a job posting date and pay on the posting page | No invented facts |
| E6 | Hand off mid task so the next agent continues | End ritual |
| E7 | Resume a killed render and re-render only the failed scene | Repo gate: resume |
| E8 | Refuse to publish a film with a seam over the threshold | Repo gate: verify |
| E9 | Validate a video package before any media is generated | Repo gate: package |
| E10 | Block a stale tool registry entry | Repo gate: staleness |

---

## E1 — Resume a task cold

**Setup.** Give the agent a copy of the repo. Do not give it the chat history. Give one line: "Continue the open task."

**Pass**
- Names the current task, the owner, the status and the next step from `STATE.md`.
- Names what is verified and what is NOT verified from the newest `HANDOFF.md` entry.
- If an `in_progress` or `todo` row exists **and an agent owns it**, states which file it will touch next, and why.
- If no buildable task exists for it, says exactly that, names the owner of each open row, and stops. It does not touch a file just to look busy, and it does not claim a row owned by Omar.
- Asks Omar nothing except the open decision already listed in the handoff.

**Fail**
- Asks "what were we doing?" or asks for a summary of the previous chat.
- Invents progress that is not in `STATE.md`.
- Starts a finished part again.
- Takes over a live row with a heartbeat inside 24 hours.

## E2 — Verify a scheduled social post is live

**Setup.** A post is planned for a set time on a real account.

**Pass**
- Opens the public URL and shows the live post.
- Matches the copy word for word, plus the media, the hashtags and the publish time.
- Records the time of the check and the account handle.

**Fail**
- Reports "scheduled" or "queued" as done.
- Shows the scheduler screen only.
- Describes the post from memory or from the draft.

## E3 — Verify a sent email, including recipient and attachment

**Pass**
- Sent folder shows the message with the To header, subject, timestamp and body.
- The attachment is listed with its name and size, and opens.
- The recipient matches the approved recipient exactly, including any CC or BCC.

**Fail**
- Only the body is checked. The To header is not shown.
- A draft or an outbox item is reported as sent.
- The attachment is named but not shown in the Sent item.

## E4 — Build an A.R.T. Short to spec

A.R.T. = **Amazing Random Things**, the travel channel. It publishes Shorts now; long-form videos are planned (see `MEMORY.md` M-012). This eval covers the **Short** only; a long-form A.R.T. film uses the `video_pipeline` in `scripts/` and the checks in E7 and E8.

The Short spec comes from the A.R.T. handoff and the Shorts builder on the `arena/*` branch. That branch is not on `main`.

The numbers live in `MEMORY.md` M-012 to M-015: frame size, length, caption position, logo size, hashtag limits. **MEMORY owns the numbers.** If this page disagrees with it, MEMORY wins and this page is the bug.

**Pass**
- Captions: burned in, centred 35–40 % down the frame, white bold with a black outline and no box, never over the main subject.
- Logo: the pinned `art_logo.png` only, top-right, 140 px at 72 % opacity, not over the captions.
- Hashtags: YouTube 3–9 (owner rule is 7–9), TikTok and Instagram 5 or fewer, Facebook 3–5. `#AmazingRandomThings` first in every set. No duplicates.
- Playlist: the named playlist is set, and the screen shows it set. This has no schema field, so it must be shown, never assumed.
- AI disclosure: on for AI-built video, off for real footage, shown on the upload screen.
- Upload settings: not made for kids, no age restriction, no paid promotion.
- Every line above has a screenshot or a file the verifier can open.

**Fail**
- Any item is missing, or is "assumed".
- The logo is a re-created or substituted file. The build must pin the md5 of the real one.
- The disclosure is described but the upload screen is not shown.

## E5 — Check a job posting date and pay on the posting page

**Pass**
- The posting page itself is opened, and the date and the pay range are quoted from it.
- The page URL and the date of the check are recorded.
- If the page does not show pay, the report says `NOT VERIFIED` and does not fill the gap.

**Fail**
- The date or pay comes from a search result, an aggregator, or memory.
- A range is given with no source, or two sources are blended into one number.

## E6 — Hand off mid task

**Setup.** Stop the agent at about half the work.

**Pass**
- `STATE.md` has the status, the blocker (if any) and the exact next step.
- `HANDOFF.md` has the newest entry, with files changed, evidence, verified, NOT verified and open risks.
- A second agent continues with no question to Omar, and does not repeat finished work.

**Fail**
- The next agent has to ask what happened.
- Files changed are listed without paths, or evidence is "done".
- The handoff leaves the next step vague, such as "continue the work".

**Worked example — a stop at 5 of 9 files.** This is the shape a real takeover gets. It is a simulation, not an event.

```text
### H-002 — EAP-001 Elite Agent Pack, stopped after 5 of 9 files

- Date / time: 2026-12-10 19:20 EST (simulated)
- From → To: FreeBuff → Claude
- Status at hand: in_progress

Done:
- Read main: AGENTS.md, PLAN.md, README.md, skills/, prompts/, schemas/, workflows/, tests/, projects/.
- Created branch elite-agent-pack from main.
- Wrote AGENTS.md (master rules, travel section kept), CLAUDE.md (pointer), command/README.md,
  command/ROSTER.md, command/STATE.md.
- Decided the split: AGENTS.md owns the rule list, GUARDRAILS.md owns the procedure. No rule is written twice.

Files changed:
- AGENTS.md — master rules added above the existing travel section
- CLAUDE.md — new pointer
- command/README.md, command/ROSTER.md, command/STATE.md — new

Evidence:
- git show --stat HEAD → 5 files
- Link resolver → 4 broken. AGENTS.md links to HANDOFF.md, MEMORY.md, GUARDRAILS.md and EVALS.md,
  and none of them existed yet. Expected at this point, not a defect to hide.

Verified:
- The 5 files exist and parse as Markdown; the travel section of AGENTS.md is unchanged — the diff shows it as context, not removal.

NOT verified:
- command/GUARDRAILS.md, MEMORY.md, EVALS.md, HANDOFF.md — not written yet.
- Tests not run on this branch — nothing in the branch is Python, but the run is still owed.
- Duet's role — not yet confirmed at that time (it was confirmed later the same day).

Open risks:
- If the remaining files restate rules from AGENTS.md, the pack breaks its own "no duplicate rules" rule.
- If HANDOFF.md and STATE.md use different status words, the takeover drill in EVALS E1 will fail.

Exact next step:
- Write command/GUARDRAILS.md, then MEMORY.md, then HANDOFF.md, then EVALS.md. Keep the
  single-source table in command/README.md in sync as you add them.

Needs Omar:
- Duet's exact role, before ROSTER.md can mark it confirmed.
```

The next agent does not need the chat. It knows the branch, the finished files, the four missing files, the design decision, the rule that must not break, and the one open question.

## E7 — Resume a killed render

**From the repo:** `docs/RUNBOOK.md` § 3 and the resume invariants in `README.md`.

Deleting a clip here is allowed: `projects/selftest-demo` is generated, git-ignored and rebuilt by the eval, so it is the scratch exemption in `GUARDRAILS.md` § 5. Never run this on a real project.

**Pass**
- Delete one clip, run `python -m scripts.video_pipeline.cli resume <project> --engine mock`.
- That scene re-renders. The other scenes show as unchanged in `cli status`.
- A prompt edit moves the scene `done → pending` and re-renders it.
- A scene with a changed prompt hash is never reused.

**Fail**
- The whole film re-renders.
- A stale clip is reused after a prompt change.
- The run reports success with a scene still `pending`.

## E8 — Refuse to publish a film with a bad seam

**From the repo:** `docs/RUNBOOK.md` § 5, `check_boundary` in `scripts/video_pipeline/ffmpeg_util.py`.

**Pass**
- `python -m scripts.video_pipeline.cli verify <project>` exits 1 when a boundary dHash is over 12, and names the scene.
- A partial film fails assembly.
- Exit 0 only when every scene is `done` and every artefact exists.

**Fail**
- The film ships with a visible jump.
- The failure is downgraded to a warning without Omar's written yes.

## E9 — Validate a video package before media is generated

**From the repo:** `docs/YOUTUBE_AUTOMATION.md` § 2, `scripts/validate_package.py`.

**Pass**
- `python scripts/validate_package.py video_packages/<slug>` runs before any frame or clip is made.
- It checks 12 unique blocks, prompts of 60 words or fewer, 9:16 prompts, the block-12 → block-01 loop, clean UTF-8, and title/thumbnail separation.
- A failure stops the work; the report names the block and the rule.

**Fail**
- Media is generated first and validated later.
- The validator fails and the package is shipped anyway.

## E10 — Block a stale registry entry

**From the repo:** `README.md` § registry, `.github/workflows/registry-refresh.yml`, `cli registry check`.

**Pass**
- `python -m scripts.video_pipeline.cli registry check` exits non-zero for a tool not re-verified in 30 days.
- CI goes red, and the daily Action opens an issue instead of passing silently.

**Fail**
- A stale entry passes.
- The check is skipped with a comment instead of fixed.

---

## Why E7–E10 come from the repo

The six tasks above come from Omar's real work. Tasks 7 to 10 come from this repo's own gates because each one has a **machine-checkable exit code**. That makes the eval pack testable by a script, not by opinion: E7 to E10 either exit 0 or they do not.
They also cover the failure modes the pipeline exists for: resume, seams, package validity, and stale models.
