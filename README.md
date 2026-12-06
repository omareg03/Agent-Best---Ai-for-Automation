# Agent-Best — AI for Automation

**A production pipeline for long-form AI video: 3–15 minute films that don't drift, don't jump at the cuts, and don't restart from zero when a render dies.**

Most "AI video" repos give you a prompt and a 5-second clip. A 12-minute film is 40–90 clips, and at that length five things break: the character changes face, every cut is visible, narration never matches clip length, one crash costs the whole render, and the model you integrated is deprecated by the time you ship. This repo is built around those five failures.

```bash
git clone https://github.com/omareg03/Agent-Best---Ai-for-Automation && cd Agent-Best---Ai-for-Automation
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && export PYTHONPATH=.
python -m scripts.video_pipeline.cli selftest      # 26 checks, ~8s, no GPU, no API key
```

```
SELFTEST PASS  (26/26 checks, 8.3s)
final: projects/selftest-demo/renders/final.mp4  (13.92s)
```

That command renders a real film end-to-end on your machine with **mock models and real FFmpeg** — keyframes, narration, chained clips, seam measurement, concat, loudness normalisation, burned karaoke captions — and then deliberately deletes a clip and edits a prompt to prove that resume and invalidation work. Demo output: [`assets/demo/selftest.mp4`](assets/demo/selftest.mp4).

---

## Proof before claims

Every number below came from a run in this repo, not an estimate.

| Claim | Evidence |
|---|---|
| Offline end-to-end works on a CPU-only box | `selftest` → **26/26 checks**, 8.3 s |
| A full long-form film renders | `projects/example`: **12 scenes → 109.65 s master**, verify PASS |
| Continuity is measured, not assumed | max boundary dHash across 12 chained scenes: **7** (threshold 12) |
| Resume is surgical | after deleting 1 clip: that scene re-rendered, the other 11 untouched |
| Prompt edits invalidate stale footage | `done → pending` on prompt change (asserted) |
| Unit + integration coverage | **34 tests pass** in ~1 s |
| FFmpeg behaviour is verified, not assumed | 7.0.2 static; `libass`, `loudnorm`, `sidechaincompress`, `tpad` all exercised |

```bash
python -m scripts.video_pipeline.cli plan example --engine wan22_flf2v
python -m scripts.video_pipeline.cli run  example --engine wan22_flf2v
python -m scripts.video_pipeline.cli resume example --engine wan22_flf2v
python -m scripts.video_pipeline.cli verify example
```

---

## The five failure domains (and the mechanism for each)

| # | Failure | What it looks like | Mechanism in this repo |
|---|---|---|---|
| 1 | **Identity drift** | Shot 12 is a different person | Master character sheet generated once → every keyframe conditioned on it (`keyframes.py`) |
| 2 | **Temporal seams** | A visible jump at every cut | Clip N+1 starts on clip N's **extracted last clean frame** (FLF2V), then the seam is *measured* with dHash and fails the run above threshold |
| 3 | **Duration mismatch** | 7.4 s of narration over a 5.0 s clip | Narration is generated **first**; the clip is fitted to it (`tpad` hold / ping-pong / trim) |
| 4 | **Unresumable renders** | Box dies at scene 31/44, start over | SQLite state + prompt-hash invalidation → re-render exactly one clip |
| 5 | **Staleness** | The model is deprecated a week later | `AI_TOOL_REGISTRY.md` with provenance, deprecation watch, and a CI staleness gate |

### Why frame chaining actually eliminates seams

```text
Scene 1 ──► clip_01.mp4 ──► extract last clean frame ──┐
                                                        │ (mandatory first frame)
Scene 2 ◄── keyframe_end (imagined) ◄─────────────────┘ clip_02.mp4 ──► …
```

Two independent guarantees, because one is never enough:

1. **By construction** — with Wan 2.2 FLF2V, the first frame of the next clip *is* the last frame of the previous one.
2. **By measurement** — `check_boundary()` compares dHash of the conditioning frame against frame 0 of the result. Distance > 12 → `VerificationError`, the scene is marked failed, and the film is not published with a visible jump.

Naive chaining (`ffmpeg -sseof -0.04`) fails in practice because clips often end on a fade or black frame. `extract_last_clean_frame()` samples a short tail, rejects near-black frames (luma < 10) and takes the last surviving one — the black-frame guard is covered by a test.

---

## Engine matrix

| Engine | VRAM | Clip length | Licence | Role |
|---|---|---|---|---|
| `wan22_flf2v` | 16–24 GB (FP8/GGUF) | 81 frames @ 16 fps | **Apache-2.0** | **Primary** — true first/last-frame conditioning |
| `wan22_ti2v_5b` | 8–12 GB | 121 frames @ 24 fps | **Apache-2.0** | Low-VRAM (Kaggle T4, RTX 3060, laptop) |
| `framepack_long_i2v` | 6 GB | 60–120 s single take | Apache-2.0 | Legacy; upstream is unmaintained — pin your models |
| `gemini_omni` | hosted | 3–15 s → 30 s | Paid API (~$0.07/s) | Hosted fallback (`gemini-omni-1.2-flash`), **probe-gated** (see limitations) |
| `mock` | none | any | — | CI / offline proof, real FFmpeg, honours first/last frame |

Engines are swappable by name: `--engine wan22_ti2v_5b`. The orchestrator has no knowledge of any specific backend.

---

## Verified facts, and the folklore this repo rejects

Live-verified **2026-12-06**; full table with sources in [`AI_TOOL_REGISTRY.md`](AI_TOOL_REGISTRY.md).

| Widely repeated claim | Reality |
|---|---|
| "Nano Banana has a free API tier" | **No free tier for API image output.** $0.0336 per 1K image (Nano Banana 2.1, GA 2026-10-06). Free access exists only in consumer surfaces that can't be automated |
| "Use `gemini-3.1-flash-image-preview` or `gemini-omni-1.1-flash`" | **`gemini-3.1-flash-image-preview` shut down 2026-06-25** (`gemini-3.1-flash-image` GA remains up at 2× the 1K cost of `gemini-nano-banana-2.1`), and **`gemini-omni-1.1-flash` retired/auto-routed 2026-12-03** → default is now `gemini-omni-1.2-flash` (~$0.07/s 720p) |
| "Kling/Hailuo free daily tiers are automatable" | Kling Basic ($0): **no daily login credits** (promotional/trial only), **web only**, watermarked, **non-commercial** (ToS §4.6). Hailuo: one-time 3-day welcome grant, 0 monthly credits |
| "FramePack is state of the art" | Still the cheapest path to 60–120 s takes on 6 GB, but upstream is **unmaintained** → legacy, not default |
| "edge-tts just works" | **Broke around 2026-10-10** (Sec-MS-GEC change → HTTP 403 before 7.3.0; latest 7.4.2). Needs ≥ 7.3.1, and it 403s from GitHub runners, so it is not a CI engine |
| "Open weights = Apache-2.0" | HunyuanVideo 1.5's licence **excludes the EU, UK and South Korea**. LTX-2.x is free only below $10M revenue. F5-TTS weights are CC-BY-NC. Chatterbox retired upstream Aug 2026. n8n is source-available, not open source |

The registry is enforced, not decorative: `registry check` fails CI when a tool goes 30 days without re-verification, and a daily Action opens an issue instead of silently rotting.

---

## Architecture

```text
storyboard.json ──validate──► plan (durations, scene count, cost — before any GPU time)
                                   │
      ┌────────────────────────────┼─────────────────────────────┐
      ▼                            ▼                             ▼
 Stage A: identity          Stage B: video                Stage C: audio/assembly
 character sheet            FLF2V chain from the          Kokoro/Edge/mock TTS
 2 keyframes / scene   →    previous last clean frame →   word-level timings
 (Nano Banana refs)         seam measured, not hoped      concat → loudnorm →
                                                          duck music → burn ASS
      └──────────────── SQLite state: resume from the exact failed clip ────────┘
                                   │
             GitHub Actions (assemble + schedule) · n8n (visual) · GPU box (diffuse)
```

Full detail: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) · deliberation trace: [`PLAN.md`](PLAN.md)

---

## YouTube Short packages (research-led, not vidIQ-certified)

Two 12-block packages are in [`video_packages/`](video_packages/): Koh Chang’s former Galaxy ship-hotel and a primary-source review of the Flannan Isles coat clue. Each has a storyboard, global visual/voice lock, Nano Banana reference-sheet prompt, first/last-frame and motion prompts, Manim overlay fields, SEO JSON, source notes, and safety/factual guards. The publish titles were **corrected** from the supplied working titles: The Galaxy was damaged by fire in December 2024 and dismantled in 2025, while “everything was a lie” overstates what the Flannan primary record establishes.

The workspace did not have paid vidIQ telemetry or API access. Scores, VPH, keyword volume/competition, viewed-vs-swiped, and APV remain marked **UNVERIFIED**; these are measurement targets, not promises. The Koh Chang pin is labeled approximate, not survey-grade.

New tools:

```bash
# Validate/generate crisp Manim overlay source (render needs Manim installed).
python scripts/manim_blocks.py video_packages/flannan-coat/storyboard.json \
  --output /tmp/flannan_blocks.py --fps 60
# After producing per-block WAV masters, bind each scene to measured D_i:
python scripts/manim_blocks.py video_packages/flannan-coat/storyboard.json \
  --audio-dir video_packages/flannan-coat/audio --output /tmp/flannan_blocks.py --fps 60
# After supplying WAV and MP4 media for all 12 blocks:
python scripts/long_video_chain.py video_packages/flannan-coat --fps 30 --captions --resume
python scripts/long_video_chain.py video_packages/koh-chang-ghost-ship --fps 30 --captions --resume
```

The chain engine measures each WAV duration first, fits each block, normalizes to CFR `yuv420p`, drops the first frame of blocks after the first, loudness-normalizes the narration to −14 LUFS / −1.5 dBTP / 11 LU, builds <=4-word ASS captions, and records prompts, seeds, model labels, input hashes and decoded boundary-frame hashes in `registry/pipeline_state.db`. Manim source generation was syntax-tested; actual Manim rendering still requires installation and execution. The `daily_ai_scout.yml` workflow uploads official GitHub/PyPI version signals for human review—it does not auto-certify licensing, pricing, runtime or paid account access. The importable n8n workflow and hardened private runner bridge are documented in [`docs/YOUTUBE_AUTOMATION.md`](docs/YOUTUBE_AUTOMATION.md); the bridge has not been deployed to a live n8n instance here.

### Abacus Studio → assets → ingest → assemble → upload

1. Generate/review the storyboard in Abacus Studio (or another LLM) and save UTF-8 `storyboard.json` in the package folder.
2. Run `python scripts/validate_package.py video_packages/<slug>` **before** making media. The JSON Schema plus semantic checks enforce 12 unique blocks, <=60-word visual-only prompts, standalone Nano Banana Pro 9:16 prompts, the block-12/block-01 visual loop, clean UTF-8, and SEO title/thumbnail separation.
3. Export stills as `assets/frames/frame_01.png` … `frame_12.png`; optionally export block video as `assets/clips/block_01_<suffix>.mp4` … `block_12_<suffix>.mp4`. Read each package's `assets/README.md`. Binary assets use Git LFS; `.gitkeep` preserves empty folders without fake media.
4. Run `python scripts/ingest_assets.py video_packages/<slug>`. Intake hashes frames/clips into `registry/pipeline_state.db`, updates each block `planned → keyframed → clipped`, and creates a deterministic Ken Burns MP4 for any keyframed block that lacks a clip. It reports missing narration WAVs separately—fallback video does not synthesize voice audio.
5. Review the report and run `python scripts/validate_package.py video_packages/<slug>`, then assemble with `python scripts/long_video_chain.py video_packages/<slug> --fps 30 --captions --resume` after all audio masters exist.
6. Inspect the output, citations, rights, captions, audio, frame seams and disclosures; upload manually. No automated upload is implied.

New package: [`silent-evidence-ninth-legion`](video_packages/silent-evidence-ninth-legion/PRODUCTION_NOTES.md). It avoids presenting the popular “5,000 vanished in Scotland” story as established history; the scholarly evidence points to a more complicated and unresolved record.

### Invariants enforced by code (not documentation)

- A scene is reusable **only** if `status='done'` **and** the file exists **and** the prompt hash matches.
- Editing a prompt **template** invalidates every scene (fingerprint is part of the hash) — no silent mixing of two styles.
- A failed scene **never** anchors the next one (chaining from stale footage is worse than a clean cut).
- Assembly **refuses** to run on a partial film.
- Frame rate is set on the encoder **and asserted** — FFmpeg 7 silently re-times a graph ending in `setpts=PTS-STARTPTS` to 25 fps.
- Caption cues are clamped inside the **measured** audio duration.
- Money is spent only after a successful `probe()`.

---

## Repository layout

```text
prompts/        director system prompt, storyboard schema, style & caption guides,
                character-sheet and keyframe templates (editing these invalidates renders)
workflows/
  comfyui/      tokenised API graphs: Wan 2.2 FLF2V, TI2V-5B, FramePack long-take
  n8n/          importable workflows: 24h registry refresh, storyboard→render webhook
scripts/
  video_pipeline/   the package (config, state, media, captions, align, tts,
                    keyframes, engines/, pipeline, selftest, registry_update)
  validate_comfy.py graph validator (offline structure + live /object_info diff)
database/       SQLite schema (projects, scenes, append-only events, renders)
registry/       tools.json (source of truth), history.jsonl
.github/workflows/  ci · registry-refresh (daily) · render-assembly (CPU) · gpu-render
docs/           ARCHITECTURE · RUNBOOK · KAGGLE_COLAB_GPU · N8N_AND_AUTOMATION
tests/          34 tests: timing arithmetic, subtitle escaping, resume, seams, encodes
projects/       example film (12 scenes) + your projects (artefacts git-ignored)
```

---

## Automation: GitHub Actions + n8n + SQLite

| Layer | What it does | Where |
|---|---|---|
| **CI** | compile, tests, graph validation, registry render-drift check, staleness gate, offline end-to-end, uploads the rendered film as an artefact | `.github/workflows/ci.yml` |
| **Registry** | daily 06:17 UTC liveness + licence cross-check; commits the refresh; opens an issue when something is overdue | `registry-refresh.yml` |
| **Assembly** | deterministic half of the pipeline on CPU runners (no GPU needed) | `render-assembly.yml` |
| **GPU render** | self-hosted runner on your GPU box; state uploaded **even on failure** so the next run resumes | `gpu-render.yml` |
| **n8n** | visual orchestration for non-engineers, calling the same CLI — no second implementation | `workflows/n8n/` |

SQLite (WAL) holds every scene's prompt hash, seed, model, keyframe hashes, clip hash, cost and error, plus an append-only events log. That is what makes "resume from the exact failed clip" a fact rather than a hope.

---

## Honest limitations

A pipeline that hides its unknowns is a liability. These are explicit:

1. **No GPU in the build environment.** The open-weight path (`wan22_*`, `framepack`) was validated structurally — graphs parse, tokens substitute, node names come from ComfyUI's published templates — but **no Wan render was executed here**. `python scripts/validate_comfy.py --graph wan22_flf2v` diffs every node class against your server's `/object_info` before you spend GPU time. That check is the contract.
2. **Gemini Omni's wire format is unverified.** Google documents the capability, not the exact response envelope, and no API key existed here. The engine is therefore **probe-gated**: it refuses to generate until `probe()` succeeds, and on an unexpected envelope it prints the first 400 characters of the real response so the fix is a 5-line patch instead of an investigation.
3. **The mock engine produces abstract placeholder footage**, not photoreal video. Its purpose is that timings, chaining, captions and resume are *real* — which is where pipelines actually fail.
4. **No lip-sync.** Nothing in the free/self-hosted open-weight tier does reliable mouth-sync; writing scenes that need it will disappoint you.
5. **GitHub-hosted runners cannot diffuse.** They assemble, schedule and verify. Diffusion needs a GPU box — see [`docs/KAGGLE_COLAB_GPU.md`](docs/KAGGLE_COLAB_GPU.md).

## Licence

Code in this repo: **MIT** (see `LICENSE`). **Model weights are not covered by that licence** — and they differ sharply: Wan 2.2 is Apache-2.0, HunyuanVideo 1.5 excludes the EU/UK/South Korea, LTX-2.x requires a paid licence above $10M revenue, F5-TTS weights are non-commercial. The registry records the licence of every tool for exactly this reason. Check before you ship commercially.
