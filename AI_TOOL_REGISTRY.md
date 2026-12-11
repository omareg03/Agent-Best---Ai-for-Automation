# AI Tool Registry — Long-Video & Media Automation

> **Auto-generated. Do not hand-edit.** Source of truth: [`registry/tools.json`](registry/tools.json).
> Regenerate: `python -m scripts.video_pipeline.cli registry render`
> Last refresh: **2026-12-04 00:00 UTC** · next due: **2026-12-05T00:00:00+00:00**

## Status

- **24** tools tracked · **24** human/agent-verified · **20** currently usable
- Policy: refresh every **24 h**; warn after **7 d**; CI fails after **30 d** without re-verification.
- Rule: *A tool may only be used by the pipeline if confidence=verified and status=current. Anything else must be marked experimental in code and in docs.*

## ⚠️ Corrections to widely-repeated advice

These claims are common in 2025-era tutorials and are **wrong today**. The registry records the correction so the pipeline never encodes folklore.

<details><summary><strong>"Nano Banana has a free API tier"</strong> → False as of 2026-12-04.</summary>

False as of 2026-12-04. Google's pricing rows show no free tier for image OUTPUT on gemini-nano-banana-2.1, gemini-3.1-flash-image, gemini-3.1-flash-lite-image or gemini-3-pro-image. Free access exists only in consumer surfaces (Gemini app, AI Mode 25 images/24h, Flow 50 credits/day), which are not automatable.

Source: <https://aistudio.google.com/docs/pricing>

</details>

<details><summary><strong>"Kling and Hailuo have free daily tiers you can automate"</strong> → False.</summary>

False. Kling's free tier is 66 credits/day on the web app only (no API), watermarked, explicitly non-commercial, single queue. Hailuo replaced recurring daily credits with a one-time welcome grant that expires in ~3 days; its API 'free tier' is a rate limit (5 req/min legacy, 2 concurrent H3), not free clips.

Source: <https://aireiter.com/blog/kling-ai-free-tier-2026>

</details>

<details><summary><strong>"FramePack is the state of the art for long video"</strong> → It is still the cheapest path to 120 s single takes on 6 GB, but the upstream repo is effectively unmaintained (public discussion: 'project has been abandoned').</summary>

It is still the cheapest path to 120 s single takes on 6 GB, but the upstream repo is effectively unmaintained (public discussion: 'project has been abandoned'). Treat it as a legacy option, not the default.

Source: <https://github.com/lllyasviel/FramePack/discussions>

</details>

<details><summary><strong>"edge-tts just works"</strong> → It broke around 2026-10-10 (issue #490): Microsoft changed the Sec-MS-GEC token and every release before 7.</summary>

It broke around 2026-10-10 (issue #490): Microsoft changed the Sec-MS-GEC token and every release before 7.3.0 returns HTTP 403 on all requests. 7.3.0/7.3.1 (2026-10-13) added Sec-MS-GEC v2 and fixed the handshake. It also 403s from GitHub-hosted runners, so it is not a CI engine.

Source: <https://github.com/rany2/edge-tts/issues/490>

</details>

<details><summary><strong>"Open weights means Apache-2.0"</strong> → No.</summary>

No. HunyuanVideo 1.5 is under a Tencent community licence that explicitly does not apply in the EU, UK or South Korea. LTX-2.x is free only below $10M annual revenue. F5-TTS weights are CC-BY-NC, Fish Audio S2 is research-only, n8n is source-available (Sustainable Use License) not open source. Licence is a first-class field in this registry.

Source: <https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5>

</details>

## ⏳ Deprecation watch

| Tool | Model ID | Shutdown | Days left | Action |
|---|---|---|---|---|
| Gemini Omni 1.1 Flash | `gemini-omni-1.1-flash` | 2026-12-03 | **passed** | 🚫 do not start new work |

## Image & Character Anchors

| Tool | Model / ID | Licence | Cost | Hardware | Status | Role |
|---|---|---|---|---|---|---|
| [Nano Banana 2.1 (Gemini 3.1 Flash Image successor)](https://aistudio.google.com/docs/models/gemini-nano-banana-2.1) | `gemini-nano-banana-2.1` | Proprietary API | $0.0336 / 1K image ($0.0168 batch); 2K $0.0504; 4K $0.113 | hosted | ✅ current | **primary** |
| [FLUX.1 (local)](https://github.com/black-forest-labs/flux) | `flux1-schnell / flux1-dev` | Apache-2.0 (schnell) / non-commercial (dev) | $0 (local) | 12-24 GB VRAM | ✅ current | fallback |
| [Nano Banana 2](https://aistudio.google.com/docs/deprecations) | `gemini-3.1-flash-image` | Proprietary API | $0.045 (0.5K) / $0.067 (1K) / $0.101 (2K) / $0.151 (4K) | hosted | 🕰️ legacy | **avoid** |
| [Nano Banana Pro](https://aistudio.google.com/docs/pricing) | `gemini-3-pro-image` | Proprietary API | $0.134 / 1K-2K; $0.24 / 4K | hosted | ✅ current | premium |

<details><summary>Notes, free-tier reality and verification dates</summary>

**Nano Banana 2.1 (Gemini 3.1 Flash Image successor)** — free tier: None for API image output. Commercial use: Yes (paid). Verified 2026-12-04 (verified).
> GA 2026-10-06 (stable, no shutdown date announced). Up to 14 reference images (up to 4 characters + 10 objects) -> this is the identity-lock workhorse. SynthID watermark on every output. Consumer app access is free but not scriptable. Pricing unchanged on 2026-12-04 (Google docs moved to aistudio.google.com/docs).

**FLUX.1 (local)** — free tier: Fully free when self-hosted (electricity only). Commercial use: schnell yes / dev no. Verified 2026-12-04 (verified).
> Offline fallback when no API budget exists. Weaker identity retention than Nano Banana references; needs IP-Adapter/InstantID for faces. Licence differs per checkpoint: FLUX.1 [schnell] is Apache-2.0, every [dev] variant (incl. Kontext/Krea/Fill) is the FLUX.1-dev Non-Commercial License (commercial licence via bfl.ai). Upstream inference repo last pushed 2025-07-31.

**Nano Banana 2** — free tier: None. Commercial use: Yes (paid). Verified 2026-12-04 (verified).
> CORRECTED 2026-12-04: Google lists gemini-3.1-flash-image as stable with NO shutdown date announced (recommended replacement: gemini-nano-banana-2.1). The earlier 'shutdown 2026-10-29' entry was wrong; the preview id gemini-3.1-flash-image-preview is what shut down (2026-06-25). Still avoid: 2x the 1K price of 2.1 and superseded. keyframes.py still hard-refuses this id with the old shutdown message.

**Nano Banana Pro** — free tier: None. Commercial use: Yes (paid). Verified 2026-12-04 (verified).
> Highest fidelity text rendering and brand consistency. Use only for hero shots: 4x the price of 2.1. Stable, no shutdown date announced (preview id shut down 2026-06-25).

</details>

## Video & Long-Video Generation

| Tool | Model / ID | Licence | Cost | Hardware | Status | Role |
|---|---|---|---|---|---|---|
| [Wan 2.2 FLF2V / I2V-A14B](https://github.com/Wan-Video/Wan2.2) | `wan2.2-i2v-a14b (FLF2V via ComfyUI Wan22 14B FLF2V template)` | Apache-2.0 | $0.00 (own GPU) / ~$0.30-0.60 per clip on rented A100 | Upstream reference: 80 GB single-GPU; ComfyUI FP8/GGUF: ~16-24 GB | ✅ current | **primary** |
| [FramePack](https://github.com/lllyasviel/FramePack) | `FramePackI2V_HY (13B)` | Apache-2.0 | $0.00 (own GPU) | 6 GB VRAM | 🕰️ legacy | long-take |
| [Gemini Omni 1.1 Flash](https://aistudio.google.com/docs/models/gemini-omni-flash) | `gemini-omni-1.1-flash` | Proprietary API | Billed at gemini-omni-1.2-flash rates since 2026-12-03 (~$0.07 / s 720p) | hosted | ⛔ deprecated | **avoid** |
| [Gemini Omni 1.2 Flash](https://aistudio.google.com/docs/models/gemini-omni-flash) | `gemini-omni-1.2-flash` | Proprietary API | ~$0.07 / s 720p ($0.023/s 360p, $0.104/s 1080p, $0.209/s 4K with upsampling) | hosted | ✅ current | hosted fallback |
| [Hailuo / MiniMax H3 (free tier)](https://aireiter.com/blog/hailuo-ai-pricing) | `minimax-h3` | Proprietary ToU | $0.28-0.56 / clip paid | hosted | ✅ current | manual previz only |
| [HunyuanVideo 1.5](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) | `hunyuanvideo-1.5 (8.3B)` | Tencent Hunyuan Community License | $0.00 (own GPU) | 14 GB with offloading; 24 GB comfortable | ✅ current | alternative |
| [Kling 3.0 (free web tier)](https://aireiter.com/blog/kling-ai-free-tier-2026) | `kling-3.0` | Proprietary ToU | $0 (web only) | hosted | ✅ current | manual previz only |
| [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) | `ltx-2.5 (22B DiT + Gemma 4 12B text encoder)` | LTX-2.x Community License (<$10M revenue) | $0.00 (own GPU) | Large: 22B bf16; low-VRAM via fp8-cast + CPU offload, ComfyUI int8 / NVFP4 checkpoints | ✅ current | alternative |
| [Wan 2.2 TI2V-5B](https://github.com/Wan-Video/Wan2.2) | `wan2.2-ti2v-5b` | Apache-2.0 | $0.00 (own GPU) | Upstream: 24 GB (RTX 4090) with offload; ComfyUI native offloading: ~8 GB | ✅ current | low-VRAM |

<details><summary>Notes, free-tier reality and verification dates</summary>

**Wan 2.2 FLF2V / I2V-A14B** — free tier: Fully free self-hosted. Commercial use: Yes. Verified 2026-12-04 (verified).
> First-last-frame-to-video: seams are solved by construction. 81 frames @ 16 fps default for 14B. MoE: 27B total, 14B active. ComfyUI ships the 'Wan2.2 14B FLF2V' template (docs.comfy.org/tutorials/video/wan/wan2_2).

**FramePack** — free tier: Fully free self-hosted. Commercial use: Yes. Verified 2026-12-04 (verified).
> 60 s @ 30 fps (1,800 frames) single takes on 6 GB via constant-size frame context (13B). Upstream is effectively unmaintained (last push 2025-10-16); use the ComfyUI wrapper (kijai) and pin your model files. Not the default.

**Gemini Omni 1.1 Flash** — free tier: None (paid API). Consumer surfaces: YouTube Shorts Remix, Google AI plans. Commercial use: Yes (paid). Verified 2026-12-04 (verified).
> Shut down 2026-12-03: every request to gemini-omni-1.1-flash now auto-routes to gemini-omni-1.2-flash and is billed at 1.2 rates (Google deprecations page). GA was 2026-08-27; 3-10 s output. config.DEFAULT_VIDEO_MODEL still names this id -> migrate to gemini-omni-1.2-flash. Wire format unverified in this repo -> probe-gated engine.

**Gemini Omni 1.2 Flash** — free tier: None (paid API). Commercial use: Yes (paid). Verified 2026-12-04 (verified).
> Released 2026-11-05; replaces gemini-omni-1.1-flash (auto-routed since 2026-12-03). 3-15 s output, 360p/720p/1080p/4K @ 24 fps with native audio; first/last-frame interpolation 3-10 s; per-turn extension up to 30 s total. Wire format unverified in this repo -> probe-gated engine.

**Hailuo / MiniMax H3 (free tier)** — free tier: One-time welcome credits expiring in ~3 days (daily credits removed). Commercial use: No on free tier. Verified 2026-10-26 (verified).
> API 'free tier' is a rate limit (5 req/min legacy Hailuo, 2 concurrent H3), not free clips. 6 s @ 768p, watermarked.

**HunyuanVideo 1.5** — free tier: Free self-hosted. Commercial use: Yes below 100M MAU -- BUT licence does not apply in EU / UK / South Korea. Verified 2026-12-04 (verified).
> 8.3B, 1080p via super-resolution, ~75 s per render on a 4090 with the 480p I2V step-distilled checkpoint; 14 GB minimum with offloading. Licence text re-read 2026-12-04: 'DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH KOREA'; >100M MAU needs a separate licence. Jurisdiction restriction is disqualifying for many teams -- hence not the default.

**Kling 3.0 (free web tier)** — free tier: ~66 credits/day (no rollover), 720p, watermarked, single queue. Commercial use: No on free tier. Verified 2026-10-26 (verified).
> No API on the free plan and no commercial rights: cannot be legally automated into a production pipeline. Listed for human previz only.

**LTX-2.5** — free tier: Free to self-host below $10M annual revenue. Commercial use: Yes below revenue ceiling; paid licence above. Verified 2026-12-04 (verified).
> Joint video + audio generation in one pass (audio VAE + vocoder) -- the only open-weight family here that gives you sound for free. Defaults 1024x1536 @ 24 fps; UHD 4K via the x2 spatial upscaler, 2x/4x fps via the temporal upscaler; native multishot. Code repo moved to Lightricks/LTX-2 (Apache-2.0 code; weights under the LTX-2.x Community License, free below $10M annual revenue, paid licence above). Not Apache: enterprise must read the ceiling.

**Wan 2.2 TI2V-5B** — free tier: Fully free self-hosted. Commercial use: Yes. Verified 2026-12-04 (verified).
> 720P (1280x704) @ 24 fps, 121 frames. One 16x16x4 VAE covers text- and image-to-video. Upstream's reference script needs 24 GB; ComfyUI docs say the 5B 'should fit well on 8GB vram with the ComfyUI native offloading' -- that is the free Kaggle T4 / 8 GB laptop path.

</details>

## Voice, TTS & Audio

| Tool | Model / ID | Licence | Cost | Hardware | Status | Role |
|---|---|---|---|---|---|---|
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) | `kokoro-82M-v1.0` | Apache-2.0 | $0.00 | CPU or ~2-3 GB VRAM; ~90 MB quantised | ✅ current | **primary** |
| [Chatterbox / Chatterbox Turbo](https://github.com/resemble-ai/chatterbox) | `chatterbox-turbo (350M) / chatterbox-nano (110M) / chatterbox-multilingual-v3 (500M)` | MIT | $0.00 | ~4-8 GB VRAM | 🕰️ legacy | brand voice |
| [F5-TTS](https://github.com/SWivid/F5-TTS) | `F5-TTS v1 Base` | MIT (code) / CC-BY-NC-4.0 (weights) | $0.00 | ~4 GB VRAM | ✅ current | research only |
| [Fish Audio S2 Pro](https://huggingface.co/fishaudio/s2-pro) | `fish-audio-s2-pro (~4.4B)` | Fish Audio Research License | Commercial licence required | 12-24 GB VRAM | ✅ current | research only |
| [edge-tts](https://github.com/rany2/edge-tts/releases) | `en-US-AriaNeural et al.` | LGPL-3.0-only AND MIT client; Microsoft service ToU | $0.00 | CPU | ✅ current | optional |

<details><summary>Notes, free-tier reality and verification dates</summary>

**Kokoro-82M** — free tier: Fully free, runs on CPU. Commercial use: Yes. Verified 2026-12-04 (verified).
> v1.0 (2025-01-27): 54 voices, 8 languages, Apache-licensed weights, no voice cloning; pip package kokoro 0.9.4. ~1060 Elo on community arenas. Apache-2.0 is why it is the default: the entire pipeline stays commercially shippable.

**Chatterbox / Chatterbox Turbo** — free tier: Fully free self-hosted. Commercial use: Yes (MIT); archived upstream, so no fixes. Verified 2026-12-04 (verified).
> CHANGED: upstream README says 'As of August 2026, Chatterbox is retired research and is no longer maintained' -- code stays public under MIT as an archive with no support or updates (last PyPI release chatterbox-tts 0.1.7, 2026-03-26). Still the permissive-licence option for zero-shot cloning (~5-10 s reference), but pin versions and expect no bug fixes.

**F5-TTS** — free tier: Free for research / non-commercial. Commercial use: NO (weights are non-commercial). Verified 2026-12-04 (verified).
> Excellent cloning, but README (re-read 2026-12-04, release 1.2.0 of 2026-11-26) still says code is MIT and pre-trained models are CC-BY-NC (Emilia training data). Excluded from the default pipeline for that reason alone.

**Fish Audio S2 Pro** — free tier: Research / non-commercial only. Commercial use: NO without a paid licence. Verified 2026-12-04 (verified).
> Dual-AR: 4B slow AR + 400M fast AR; 80+ languages, top of several 2026 blind-test leaderboards -- but the 'now open-source' marketing conflicts with the actual weights licence: Fish Audio Research License, research/non-commercial free, commercial use needs a separate licence from Fish Audio. Read it before you ship.

**edge-tts** — free tier: Free (unofficial use of the Edge read-aloud service). Commercial use: Unclear -- service, not a licence grant. Verified 2026-12-04 (verified).
> MUST be >= 7.3.1: Microsoft changed the Sec-MS-GEC token around 2026-10-10 (issue #490); 7.3.0 (2026-10-13) added Sec-MS-GEC v2 and every earlier release 403s. Latest 7.4.2 (2026-11-30); 7.4.0 is breaking (Python >= 3.9, edge_tts.util / data_classes removed). Reported to 403 from GitHub-hosted runners. Never the CI default; never for a client deliverable without review.

</details>

## Alignment & Captions

| Tool | Model / ID | Licence | Cost | Hardware | Status | Role |
|---|---|---|---|---|---|---|
| [WhisperX](https://pypi.org/project/whisperx/) | `whisperx 3.8.x (latest 3.8.6; wav2vec2 forced alignment)` | BSD-2-Clause | $0.00 | CPU works; GPU 30-100x faster | ✅ current | **primary** |
| [faster-whisper](https://pypi.org/project/faster-whisper/) | `CTranslate2 Whisper large-v3` | MIT | $0.00 | 2-4 GB VRAM or CPU | ✅ current | fallback |

<details><summary>Notes, free-tier reality and verification dates</summary>

**WhisperX** — free tier: Fully free. Commercial use: Yes. Verified 2026-12-04 (verified).
> Pin >=3.8.4: 3.8.2 and 3.8.3 are yanked on PyPI (3.8.2: missing word timestamps for digits/symbols, incompatible with faster-whisper<1.2.0). Latest stable 3.8.6 (2026-05-25). Alignment is a separate wav2vec2 stage -- ASR timestamps alone drift hundreds of ms.

**faster-whisper** — free tier: Fully free. Commercial use: Yes. Verified 2026-12-04 (verified).
> Still the engine inside WhisperX. No release since 1.2.1 (2025-10-31), though the repo still receives commits and the CTranslate2 runtime underneath is active (4.9.1, 2026-11-22). Word timestamps are approximate (+/-100-500 ms) -- align, don't trust.

</details>

## Orchestration & Assembly

| Tool | Model / ID | Licence | Cost | Hardware | Status | Role |
|---|---|---|---|---|---|---|
| [ComfyUI](https://docs.comfy.org/tutorials/video/wan/wan2_2) | `comfyui` | GPL-3.0 | $0.00 | GPU; CPU possible but impractical | ✅ current | **primary** |
| [FFmpeg](https://ffmpeg.org/download.html) | `ffmpeg >= 7.0 (tested 7.0.2; upstream stable 9.1)` | LGPL-2.1+ (or GPL-2.0+ depending on build flags) | $0.00 | CPU | ✅ current | assembly |
| [GitHub Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions) | `ubuntu-latest runners` | GitHub ToS | $0.00 on public repos | CPU only (no GPU) | ✅ current | scheduler |
| [n8n (self-hosted Community)](https://docs.n8n.io/n8n-community-license/community-license/license-faq) | `n8n 3.x (Docker image)` | Sustainable Use License (source-available, NOT OSI open source) | $0.00 self-hosted | Docker; 1-2 GB RAM | ✅ current | visual orchestration |

<details><summary>Notes, free-tier reality and verification dates</summary>

**ComfyUI** — free tier: Fully free self-hosted. Commercial use: Yes (GPL: obligations attach if you distribute). Verified 2026-12-04 (verified).
> Repo moved to Comfy-Org/ComfyUI (latest v0.47.0, 2026-12-02). Ships Wan 2.2 14B FLF2V and 5B TI2V templates. Our graphs are tokenised API exports; validate node classes against /object_info before rendering (scripts/validate_comfy.py).

**FFmpeg** — free tier: Fully free. Commercial use: Yes (respect the build's licence). Verified 2026-12-04 (verified).
> Verified in this repo against 7.0.2 static: libass, loudnorm, sidechaincompress, tpad, freezedetect all present. Upstream latest is 9.1 'Gauss' (2026-11-20); 7.1.6 still maintained (2026-12-01). Needs libass to burn ASS.

**GitHub Actions** — free tier: Standard runners free on public repos; private repos draw on included compute ($12/month on GitHub Free, ~2,000 Linux min). Commercial use: Yes. Verified 2026-12-04 (verified).
> Perfect for assembly, registry refresh and cron. Not for diffusion. Artifacts and logs expire after 90 days by default -- keep state in the DB + artifact, not in git. Private repo quota is now a dollar amount (Linux 2-core $0.006/min), not a minute count.

**n8n (self-hosted Community)** — free tier: Free self-hosted, unlimited executions, no node cap. Commercial use: Yes for internal use / client work where only you edit workflows; a commercial licence is required if outsiders build workflows through your instance. Verified 2026-12-04 (verified).
> n8n 3.0 went stable as 3.4.1 on 2026-11-26 (earlier 3.x were betas): Docker-only (no runnable npm package; npm 'latest' is still the 2.x line) and removes the Function / Cron / Interval nodes -> our workflows use Code + Schedule Trigger. 3.0 also lowers the Code-node task timeout default to 60 s (N8N_RUNNERS_TASK_TIMEOUT).

</details>

## Provenance & liveness

| Tool | Source | Confidence | Verified | GitHub stars | Last push | Repo | Licence check |
|---|---|---|---|---|---|---|---|
| WhisperX | <https://pypi.org/project/whisperx/> | verified | 2026-12-04 | — | — | m-bain/whisperx | not checked |
| faster-whisper | <https://pypi.org/project/faster-whisper/> | verified | 2026-12-04 | — | — | SYSTRAN/faster-whisper | not checked |
| Chatterbox / Chatterbox Turbo | <https://github.com/resemble-ai/chatterbox> | verified | 2026-12-04 | — | — | resemble-ai/chatterbox | not checked |
| F5-TTS | <https://github.com/SWivid/F5-TTS> | verified | 2026-12-04 | — | — | SWivid/F5-TTS | not checked |
| Fish Audio S2 Pro | <https://huggingface.co/fishaudio/s2-pro> | verified | 2026-12-04 | — | — | — | not checked |
| Kokoro-82M | <https://huggingface.co/hexgrad/Kokoro-82M> | verified | 2026-12-04 | — | — | hexgrad/kokoro | not checked |
| edge-tts | <https://github.com/rany2/edge-tts/releases> | verified | 2026-12-04 | — | — | rany2/edge-tts | not checked |
| FLUX.1 (local) | <https://github.com/black-forest-labs/flux> | verified | 2026-12-04 | — | — | black-forest-labs/flux | not checked |
| Nano Banana 2 | <https://aistudio.google.com/docs/deprecations> | verified | 2026-12-04 | — | — | — | not checked |
| Nano Banana 2.1 (Gemini 3.1 Flash Image successor) | <https://aistudio.google.com/docs/models/gemini-nano-banana-2.1> | verified | 2026-12-04 | — | — | — | not checked |
| Nano Banana Pro | <https://aistudio.google.com/docs/pricing> | verified | 2026-12-04 | — | — | — | not checked |
| ComfyUI | <https://docs.comfy.org/tutorials/video/wan/wan2_2> | verified | 2026-12-04 | — | — | Comfy-Org/ComfyUI | not checked |
| FFmpeg | <https://ffmpeg.org/download.html> | verified | 2026-12-04 | — | — | FFmpeg/FFmpeg | not checked |
| GitHub Actions | <https://docs.github.com/en/billing/concepts/product-billing/github-actions> | verified | 2026-12-04 | — | — | — | not checked |
| n8n (self-hosted Community) | <https://docs.n8n.io/n8n-community-license/community-license/license-faq> | verified | 2026-12-04 | — | — | n8n-io/n8n | not checked |
| FramePack | <https://github.com/lllyasviel/FramePack> | verified | 2026-12-04 | — | — | lllyasviel/FramePack | not checked |
| Gemini Omni 1.1 Flash | <https://aistudio.google.com/docs/models/gemini-omni-flash> | verified | 2026-12-04 | — | — | — | not checked |
| Gemini Omni 1.2 Flash | <https://aistudio.google.com/docs/models/gemini-omni-flash> | verified | 2026-12-04 | — | — | — | not checked |
| Hailuo / MiniMax H3 (free tier) | <https://aireiter.com/blog/hailuo-ai-pricing> | verified | 2026-10-26 | — | — | — | not checked |
| HunyuanVideo 1.5 | <https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5> | verified | 2026-12-04 | — | — | Tencent-Hunyuan/HunyuanVideo-1.5 | not checked |
| Kling 3.0 (free web tier) | <https://aireiter.com/blog/kling-ai-free-tier-2026> | verified | 2026-10-26 | — | — | — | not checked |
| LTX-2.5 | <https://huggingface.co/Lightricks/LTX-2.5> | verified | 2026-12-04 | — | — | Lightricks/LTX-2 | not checked |
| Wan 2.2 FLF2V / I2V-A14B | <https://github.com/Wan-Video/Wan2.2> | verified | 2026-12-04 | — | — | Wan-Video/Wan2.2 | not checked |
| Wan 2.2 TI2V-5B | <https://github.com/Wan-Video/Wan2.2> | verified | 2026-12-04 | — | — | Wan-Video/Wan2.2 | not checked |

---

### How to update this file

1. Read the primary source (vendor pricing/licence page, model card, repo).
2. Edit the entry in `registry/tools.json`; set `verified_at` to today and `confidence` to `verified`.
3. `python -m scripts.video_pipeline.cli registry refresh --github` (liveness + licence cross-check).
4. `python -m scripts.video_pipeline.cli registry render` and commit with the source links in the message.

CI runs the staleness gate daily; a stale primary tool fails the build rather than silently rotting.
