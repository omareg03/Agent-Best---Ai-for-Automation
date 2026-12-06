# AI Tool Registry — Long-Video & Media Automation

> **Auto-generated. Do not hand-edit.** Source of truth: [`registry/tools.json`](registry/tools.json).
> Regenerate: `python -m scripts.video_pipeline.cli registry render`
> Last refresh: **2026-12-06 01:29 UTC** · next due: **2026-12-07T01:29:14+00:00**

## Status

- **24** tools tracked · **24** human/agent-verified · **20** currently usable
- Policy: refresh every **24 h**; warn after **7 d**; CI fails after **30 d** without re-verification.
- Rule: *A tool may only be used by the pipeline if confidence=verified and status=current. Anything else must be marked experimental in code and in docs.*

## ⚠️ Corrections to widely-repeated advice

These claims are common in 2025-era tutorials and are **wrong today**. The registry records the correction so the pipeline never encodes folklore.

<details><summary><strong>"Nano Banana has a free API tier"</strong> → False as of 2026-12-06.</summary>

False as of 2026-12-06. Google's pricing rows show no free tier for image OUTPUT on gemini-nano-banana-2.1, gemini-3.1-flash-image, gemini-3.1-flash-lite-image or gemini-3-pro-image. Free access exists only in consumer surfaces (Gemini app, AI Mode, Flow), which are not automatable.

Source: <https://aistudio.google.com/docs/pricing>

</details>

<details><summary><strong>"Kling and Hailuo have free daily tiers you can automate"</strong> → False.</summary>

False. Kling's Basic ($0) tier removed free daily login credits (daily credits are subscriber-only; Basic receives only occasional promotional / ~66-credit monthly trial grants), is web-only with no free API, watermarked, and explicitly non-commercial under ToS section 4.6 (effective 2026-04-21). Hailuo's Free plan grants 0 monthly credits and only a single one-time 3-day welcome pack; its API 'free tier' is a rate limit, not free clips.

Source: <https://whizi.io/resources/kling-ai-free/>

</details>

<details><summary><strong>"FramePack is the state of the art for long video"</strong> → It is still the cheapest path to 60-120 s single takes on 6 GB, but the upstream repo is effectively unmaintained (last push 2025-10-16; public discussion: 'project has been abandoned').</summary>

It is still the cheapest path to 60-120 s single takes on 6 GB, but the upstream repo is effectively unmaintained (last push 2025-10-16; public discussion: 'project has been abandoned'). Treat it as a legacy option, not the default.

Source: <https://github.com/lllyasviel/FramePack/discussions>

</details>

<details><summary><strong>"edge-tts just works"</strong> → It broke around 2026-10-10 (issue #490): Microsoft changed the Sec-MS-GEC token and every release before 7.</summary>

It broke around 2026-10-10 (issue #490): Microsoft changed the Sec-MS-GEC token and every release before 7.3.0 returns HTTP 403 on all requests. 7.3.0/7.3.1 (2026-10-13) added Sec-MS-GEC v2 and fixed the handshake (latest 7.4.2, 2026-11-30). It also 403s from GitHub-hosted runners, so it is not a CI engine.

Source: <https://github.com/rany2/edge-tts/issues/490>

</details>

<details><summary><strong>"Open weights means Apache-2.0"</strong> → No.</summary>

No. HunyuanVideo 1.5 is under a Tencent community licence that explicitly does not apply in the EU, UK or South Korea. LTX-2.x weights are free only below $10M annual revenue. F5-TTS weights are CC-BY-NC, Fish Audio S2 Pro is research-only, and n8n is source-available (Sustainable Use License) rather than OSI open source. Licence is a first-class field in this registry.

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
| [Nano Banana Pro](https://aistudio.google.com/docs/models/gemini-3-pro-image) | `gemini-3-pro-image` | Proprietary API | $0.134 / 1K-2K; $0.24 / 4K | hosted | ✅ current | premium |

<details><summary>Notes, free-tier reality and verification dates</summary>

**Nano Banana 2.1 (Gemini 3.1 Flash Image successor)** — free tier: None for API image output. Commercial use: Yes (paid). Verified 2026-12-06 (verified).
> GA 2026-10-06 (stable, no shutdown date announced). Up to 14 reference images (up to 4 characters + 10 objects) -> identity-lock workhorse. $30/1M image output tokens ($15/1M batch; 1,120 tokens @ 1K). SynthID watermark on every output. Consumer app access is free but not scriptable.

**FLUX.1 (local)** — free tier: Fully free when self-hosted (electricity only). Commercial use: schnell yes / dev no. Verified 2026-12-06 (verified).
> Offline fallback when no API budget exists. Weaker identity retention than Nano Banana references; needs IP-Adapter/InstantID for faces. Licence differs per checkpoint: FLUX.1 [schnell] is Apache-2.0, while [dev] variants use the FLUX.1-dev Non-Commercial License.

**Nano Banana 2** — free tier: None for API image output. Commercial use: Yes (paid). Verified 2026-12-06 (verified).
> CORRECTED 2026-12-06: Google lists gemini-3.1-flash-image (GA 2026-05-28) as stable with NO shutdown date announced (recommended replacement: gemini-nano-banana-2.1). The earlier '2026-10-29' shutdown claim was erroneous -- only gemini-3.1-flash-image-preview shut down (2026-06-25). Still avoid for new work: 2x the 1K cost of 2.1 ($60/1M vs $30/1M image output tokens).

**Nano Banana Pro** — free tier: None for API image output. Commercial use: Yes (paid). Verified 2026-12-06 (verified).
> GA 2026-05-28 (stable, no shutdown date announced; preview id shut down 2026-06-25). Highest fidelity text rendering and brand consistency ($120/1M image output tokens). Use only for hero shots: 4x the 1K price of 2.1.

</details>

## Video & Long-Video Generation

| Tool | Model / ID | Licence | Cost | Hardware | Status | Role |
|---|---|---|---|---|---|---|
| [Wan 2.2 FLF2V / I2V-A14B](https://github.com/Wan-Video/Wan2.2) | `wan2.2-i2v-a14b (FLF2V via ComfyUI Wan22 14B FLF2V template)` | Apache-2.0 | $0.00 (own GPU) / ~$0.30-0.60 per clip on rented A100 | Upstream reference: 80 GB single-GPU; ComfyUI FP8/GGUF: ~16-24 GB | ✅ current | **primary** |
| [FramePack](https://github.com/lllyasviel/FramePack) | `FramePackI2V_HY (13B)` | Apache-2.0 | $0.00 (own GPU) | 6 GB VRAM | 🕰️ legacy | long-take |
| [Gemini Omni 1.1 Flash](https://aistudio.google.com/docs/deprecations) | `gemini-omni-1.1-flash` | Proprietary API | Billed at gemini-omni-1.2-flash rates since 2026-12-03 (~$0.07 / s 720p) | hosted | ⛔ deprecated | **avoid** |
| [Gemini Omni 1.2 Flash](https://aistudio.google.com/docs/models/gemini-omni-flash) | `gemini-omni-1.2-flash` | Proprietary API | ~$0.07 / s 720p ($0.023/s 360p, $0.104/s 1080p, $0.209/s 4K with upsampling) | hosted | ✅ current | hosted fallback |
| [Hailuo / MiniMax H3 (free tier)](https://wavespeed.ai/blog/cost-and-billing/hailuo-ai-pricing-2026/) | `minimax-h3 / hailuo-2.3` | Proprietary ToU | ~$0.27-0.56 / clip paid ($14.99/mo Standard) | hosted | ✅ current | manual previz only |
| [HunyuanVideo 1.5](https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5) | `hunyuanvideo-1.5 (8.3B)` | Tencent Hunyuan Community License | $0.00 (own GPU) | 14 GB with offloading; 24 GB comfortable | ✅ current | alternative |
| [Kling (free Basic web tier)](https://whizi.io/resources/kling-ai-free/) | `kling-basic-web` | Proprietary ToU | $0 (web only) | hosted | ✅ current | manual previz only |
| [LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) | `ltx-2.5 (22B DiT + Gemma 4 12B text encoder)` | Apache-2.0 (code) / LTX-2.x Community License (<$10M ARR, weights) | $0.00 (own GPU) | 22B bf16 full/distilled; low-VRAM via ComfyUI int8 / NVFP4 + CPU offload | ✅ current | alternative |
| [Wan 2.2 TI2V-5B](https://docs.comfy.org/tutorials/video/wan/wan2_2) | `wan2.2-ti2v-5b` | Apache-2.0 | $0.00 (own GPU) | Upstream: 24 GB (RTX 4090) with offload; ComfyUI native offloading: ~8 GB | ✅ current | low-VRAM |

<details><summary>Notes, free-tier reality and verification dates</summary>

**Wan 2.2 FLF2V / I2V-A14B** — free tier: Fully free self-hosted. Commercial use: Yes. Verified 2026-12-06 (verified).
> First-last-frame-to-video: seams are solved by construction. 81 frames @ 16 fps default for 14B. MoE: 27B total, 14B active. ComfyUI ships official Wan2.2 14B FLF2V templates (docs.comfy.org/tutorials/video/wan/wan2_2).

**FramePack** — free tier: Fully free self-hosted. Commercial use: Yes. Verified 2026-12-06 (verified).
> 60-120 s single takes at 30 fps on 6 GB via constant-size frame context. Upstream is unmaintained (last push 2025-10-16); use the ComfyUI wrapper (kijai) and pin model files. Not the default.

**Gemini Omni 1.1 Flash** — free tier: None (paid API). Consumer surfaces: YouTube Shorts Remix, Google AI plans. Commercial use: Yes (paid). Verified 2026-12-06 (verified).
> Deprecated / shut down 2026-12-03: API requests to gemini-omni-1.1-flash now automatically route to gemini-omni-1.2-flash at 1.2 rates. Preview id gemini-omni-flash-preview shut down 2026-10-22. Pipeline default migrated to gemini-omni-1.2-flash.

**Gemini Omni 1.2 Flash** — free tier: None (paid API). Commercial use: Yes (paid). Verified 2026-12-06 (verified).
> GA 2026-11-05; replaces gemini-omni-1.1-flash (auto-routed since 2026-12-03). 3-15 s output at 24 fps (360p/720p/1080p/4K) with native audio; 3-10 s first/last-frame interpolation; per-turn video extension up to 30 s total ($12/1M video output tokens @ 5,792 tokens/s for 720p). Wire format unverified in this repo -> probe-gated engine.

**Hailuo / MiniMax H3 (free tier)** — free tier: 0 monthly credits; single one-time welcome pack expiring 3 days after grant. Commercial use: No on free tier. Verified 2026-12-06 (verified).
> Recurring daily free credits were discontinued; Free ($0) offers only a one-time 3-day welcome pack on Hailuo-series models at 768p with watermark. API 'free tier' is a rate limit, not free clips.

**HunyuanVideo 1.5** — free tier: Free self-hosted. Commercial use: Yes below 100M MAU -- BUT licence does not apply in EU / UK / South Korea. Verified 2026-12-06 (verified).
> 8.3B, 1080p via super-resolution, ~75 s per render on a 4090 with step-distilled checkpoint. Primary LICENSE text re-verified 2026-12-06: 'THIS LICENSE AGREEMENT DOES NOT APPLY IN THE EUROPEAN UNION, UNITED KINGDOM AND SOUTH KOREA' and >100M MAU requires separate license.

**Kling (free Basic web tier)** — free tier: $0 Basic plan: no daily login credits (promotional / ~66-credit monthly trial only), 720p, watermarked. Commercial use: No on free tier (ToS section 4.6). Verified 2026-12-06 (verified).
> Daily login credits are restricted to paid subscribers; Basic ($0) includes no guaranteed monthly subscription credits (only promotional/trial grants), carries a watermark, has no free API, and explicitly bars commercial use without paid subscription. Manual previz only.

**LTX-2.5** — free tier: Free to self-host below $10M annual revenue. Commercial use: Yes below $10M entity revenue ceiling; paid licence above. Verified 2026-12-06 (verified).
> Joint video + audio generation in one pass (DiffVAE / ConvVAE + Audio VAE) plus native multishot generation and optional duration predictor. Code in Lightricks/LTX-2 (v1.6.3, 2026-11-24) is Apache-2.0; weights are governed by LTX-2.x Community License (<$10M entity revenue).

**Wan 2.2 TI2V-5B** — free tier: Fully free self-hosted. Commercial use: Yes. Verified 2026-12-06 (verified).
> 720P (1280x704) @ 24 fps, 121 frames. One high-compression VAE covers text- and image-to-video. Upstream reference script requires 24 GB, while ComfyUI native offloading fits 8 GB VRAM (Kaggle T4 / laptop path).

</details>

## Voice, TTS & Audio

| Tool | Model / ID | Licence | Cost | Hardware | Status | Role |
|---|---|---|---|---|---|---|
| [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) | `kokoro-82M-v1.0` | Apache-2.0 | $0.00 | CPU or ~2-3 GB VRAM; ~90 MB quantised | ✅ current | **primary** |
| [Chatterbox / Chatterbox Multilingual V3](https://github.com/resemble-ai/chatterbox) | `chatterbox-turbo (350M) / chatterbox-multilingual-v3 (500M)` | MIT | $0.00 | ~4-8 GB VRAM | 🕰️ legacy | brand voice |
| [F5-TTS](https://github.com/SWivid/F5-TTS) | `F5-TTS v1 Base (repo release 1.2.0)` | MIT (code) / CC-BY-NC-4.0 (weights) | $0.00 | ~4 GB VRAM | ✅ current | research only |
| [Fish Audio S2 Pro](https://huggingface.co/fishaudio/s2-pro) | `fishaudio/s2-pro (4B Slow AR + 400M Fast AR)` | Fish Audio Research License | Commercial licence required (business@fish.audio) | 12-24 GB VRAM | ✅ current | research only |
| [edge-tts](https://pypi.org/project/edge-tts/) | `en-US-AriaNeural et al. (edge-tts >= 7.3.1, latest 7.4.2)` | LGPL-3.0-only AND MIT client; Microsoft service ToU | $0.00 | CPU | ✅ current | optional |

<details><summary>Notes, free-tier reality and verification dates</summary>

**Kokoro-82M** — free tier: Fully free, runs on CPU. Commercial use: Yes. Verified 2026-12-06 (verified).
> v1.0 (2025-01-27, SHA256 prefix 496dba11): 54 voices, 8 languages, PyPI kokoro 0.9.4, no voice cloning. Apache-2.0 code + weights keep the entire pipeline commercially shippable.

**Chatterbox / Chatterbox Multilingual V3** — free tier: Fully free self-hosted. Commercial use: Yes (MIT archive; unmaintained upstream). Verified 2026-12-06 (verified).
> CHANGED: upstream README states 'As of August 2026, Chatterbox is retired research and is no longer maintained' (code remains public under MIT as an archive with no support or updates; PyPI chatterbox-tts 0.1.7, 2026-03-26). Pin versions if used for zero-shot cloning.

**F5-TTS** — free tier: Free for research / non-commercial. Commercial use: NO (pre-trained weights are CC-BY-NC due to Emilia dataset). Verified 2026-12-06 (verified).
> Latest tag 1.2.0 (2026-11-26). Code is MIT, but pre-trained weights remain CC-BY-NC-4.0 -- excluded from commercial default paths.

**Fish Audio S2 Pro** — free tier: Research / non-commercial only. Commercial use: NO without a separate commercial licence. Verified 2026-12-06 (verified).
> Dual-AR architecture (4B Slow AR + 400M Fast AR, SGLang streaming, 80+ languages, inline [tag] prosody control). Model card explicitly specifies Fish Audio Research License: non-commercial/research free, commercial use requires a separate paid licence.

**edge-tts** — free tier: Free (unofficial use of the Edge read-aloud service). Commercial use: Unclear -- consumer service ToU, not a commercial TTS licence grant. Verified 2026-12-06 (verified).
> MUST be >= 7.3.1: Microsoft changed Sec-MS-GEC around 2026-10-10 (issue #490) and <7.3.0 returns HTTP 403. Latest PyPI release is 7.4.2 (2026-11-30; 7.4.0 removed edge_tts.util/data_classes). 403s from GitHub-hosted runners -> never CI default.

</details>

## Alignment & Captions

| Tool | Model / ID | Licence | Cost | Hardware | Status | Role |
|---|---|---|---|---|---|---|
| [WhisperX](https://pypi.org/project/whisperx/) | `whisperx 3.8.x (latest 3.8.6; wav2vec2 forced alignment)` | BSD-2-Clause | $0.00 | CPU works; GPU 30-100x faster | ✅ current | **primary** |
| [faster-whisper](https://pypi.org/project/faster-whisper/) | `CTranslate2 Whisper large-v3 (faster-whisper 1.2.1)` | MIT | $0.00 | 2-4 GB VRAM or CPU | ✅ current | fallback |

<details><summary>Notes, free-tier reality and verification dates</summary>

**WhisperX** — free tier: Fully free. Commercial use: Yes. Verified 2026-12-06 (verified).
> Pin >=3.8.4: PyPI confirms 3.8.2 and 3.8.3 remain yanked (missing word timestamps for digits/symbols). Latest stable is 3.8.6 (2026-05-25). Forced wav2vec2 alignment stage prevents raw ASR timestamp drift.

**faster-whisper** — free tier: Fully free. Commercial use: Yes. Verified 2026-12-06 (verified).
> ASR engine inside WhisperX. Latest PyPI release 1.2.1 (2025-10-31); underlying CTranslate2 runtime actively maintained (4.9.2 released 2026-12-04). Word-level timestamps without wav2vec2 alignment remain approximate (+/-100-500 ms).

</details>

## Orchestration & Assembly

| Tool | Model / ID | Licence | Cost | Hardware | Status | Role |
|---|---|---|---|---|---|---|
| [ComfyUI](https://docs.comfy.org/tutorials/video/wan/wan2_2) | `comfyui (v0.47.0)` | GPL-3.0 | $0.00 | GPU; CPU possible but impractical | ✅ current | **primary** |
| [FFmpeg](https://ffmpeg.org/download.html) | `ffmpeg >= 7.0 (upstream 9.1 / 9.0.3; imageio-ffmpeg static 9.0.2)` | LGPL-2.1+ (or GPL-2.0+ depending on build flags) | $0.00 | CPU | ✅ current | assembly |
| [GitHub Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions) | `ubuntu-latest runners` | GitHub ToS | $0.00 on public repos | CPU only (no GPU) | ✅ current | scheduler |
| [n8n (self-hosted Community)](https://docs.n8n.io/changelog/v30-breaking-changes) | `n8n 3.x (Docker image, latest n8n@3.4.4)` | Sustainable Use License (source-available, NOT OSI open source) | $0.00 self-hosted | Docker; 1-2 GB RAM | ✅ current | visual orchestration |

<details><summary>Notes, free-tier reality and verification dates</summary>

**ComfyUI** — free tier: Fully free self-hosted. Commercial use: Yes (GPL-3.0 copyleft obligations attach if redistributing software). Verified 2026-12-06 (verified).
> Canonical repo is Comfy-Org/ComfyUI (latest release v0.47.0, 2026-12-02). Ships official Wan 2.2 14B FLF2V and 5B TI2V templates. Validate graphs against /object_info via scripts/validate_comfy.py before GPU spend.

**FFmpeg** — free tier: Fully free. Commercial use: Yes (respect the build's licence). Verified 2026-12-06 (verified).
> Upstream latest releases: 9.1 'Gauss' (2026-11-20) and 9.0.3 'Lei' (2026-11-28), signed with PGP + post-quantum RFC 9980 (.pq.asc). Live-verified in this sandbox with imageio-ffmpeg static v9.0.2: ass (libass), loudnorm, sidechaincompress, and tpad filters all present.

**GitHub Actions** — free tier: Standard runners free on public repos; private repos draw from monthly included compute ($12/mo on Free, $0.006/min 2-core Linux). Commercial use: Yes. Verified 2026-12-06 (verified).
> Standard GitHub-hosted runners remain free on public repos. Private repo compute draws against dollar-denominated monthly included compute; artifact storage accrues hourly in GB-Hours (90-day default retention). Keep state in SQLite + artifacts, not Git.

**n8n (self-hosted Community)** — free tier: Free self-hosted, unlimited executions, no node cap. Commercial use: Yes for internal use / client work where only you edit workflows; commercial licence required if external users build workflows through your instance. Verified 2026-12-06 (verified).
> n8n 3.0 reached GA as 3.4.1 on 2026-11-26 (latest tag n8n@3.4.4, 2026-12-04). Self-hosted 3.x is Docker-only (no runnable npm package) and removes Function, Cron, Interval, and legacy OpenAI nodes -> our workflows use Code + Schedule Trigger.

</details>

## Provenance & liveness

| Tool | Source | Confidence | Verified | GitHub stars | Last push | Repo | Licence check |
|---|---|---|---|---|---|---|---|
| WhisperX | <https://pypi.org/project/whisperx/> | verified | 2026-12-06 | 26.5k | 2026-11-21 | m-bain/whisperx | match |
| faster-whisper | <https://pypi.org/project/faster-whisper/> | verified | 2026-12-06 | 27.3k | 2026-11-25 | SYSTRAN/faster-whisper | match |
| Chatterbox / Chatterbox Multilingual V3 | <https://github.com/resemble-ai/chatterbox> | verified | 2026-12-06 | 28.5k | 2026-11-04 | resemble-ai/chatterbox | match |
| F5-TTS | <https://github.com/SWivid/F5-TTS> | verified | 2026-12-06 | 15.7k | 2026-11-26 | SWivid/F5-TTS | match |
| Fish Audio S2 Pro | <https://huggingface.co/fishaudio/s2-pro> | verified | 2026-12-06 | 34.0k | 2026-11-14 | fishaudio/fish-speech | match |
| Kokoro-82M | <https://huggingface.co/hexgrad/Kokoro-82M> | verified | 2026-12-06 | 10.6k | 2025-08-06 | hexgrad/kokoro | match |
| edge-tts | <https://pypi.org/project/edge-tts/> | verified | 2026-12-06 | 12.7k | 2026-12-05 | rany2/edge-tts | match |
| FLUX.1 (local) | <https://github.com/black-forest-labs/flux> | verified | 2026-12-06 | 26.1k | 2025-07-31 | black-forest-labs/flux | match |
| Nano Banana 2 | <https://aistudio.google.com/docs/deprecations> | verified | 2026-12-06 | — | — | — | not checked |
| Nano Banana 2.1 (Gemini 3.1 Flash Image successor) | <https://aistudio.google.com/docs/models/gemini-nano-banana-2.1> | verified | 2026-12-06 | — | — | — | not checked |
| Nano Banana Pro | <https://aistudio.google.com/docs/models/gemini-3-pro-image> | verified | 2026-12-06 | — | — | — | not checked |
| ComfyUI | <https://docs.comfy.org/tutorials/video/wan/wan2_2> | verified | 2026-12-06 | 150.1k | 2026-12-06 | Comfy-Org/ComfyUI | match |
| FFmpeg | <https://ffmpeg.org/download.html> | verified | 2026-12-06 | 69.0k | 2026-12-05 | FFmpeg/FFmpeg | match |
| GitHub Actions | <https://docs.github.com/en/billing/concepts/product-billing/github-actions> | verified | 2026-12-06 | — | — | — | not checked |
| n8n (self-hosted Community) | <https://docs.n8n.io/changelog/v30-breaking-changes> | verified | 2026-12-06 | 213.2k | 2026-12-06 | n8n-io/n8n | match |
| FramePack | <https://github.com/lllyasviel/FramePack> | verified | 2026-12-06 | 17.4k | 2025-10-16 | lllyasviel/FramePack | match |
| Gemini Omni 1.1 Flash | <https://aistudio.google.com/docs/deprecations> | verified | 2026-12-06 | — | — | — | not checked |
| Gemini Omni 1.2 Flash | <https://aistudio.google.com/docs/models/gemini-omni-flash> | verified | 2026-12-06 | — | — | — | not checked |
| Hailuo / MiniMax H3 (free tier) | <https://wavespeed.ai/blog/cost-and-billing/hailuo-ai-pricing-2026/> | verified | 2026-12-06 | — | — | — | not checked |
| HunyuanVideo 1.5 | <https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5> | verified | 2026-12-06 | 4.6k | 2026-04-10 | Tencent-Hunyuan/HunyuanVideo-1.5 | match |
| Kling (free Basic web tier) | <https://whizi.io/resources/kling-ai-free/> | verified | 2026-12-06 | — | — | — | not checked |
| LTX-2.5 | <https://huggingface.co/Lightricks/LTX-2.5> | verified | 2026-12-06 | 10.5k | 2026-11-24 | Lightricks/LTX-2 | match |
| Wan 2.2 FLF2V / I2V-A14B | <https://github.com/Wan-Video/Wan2.2> | verified | 2026-12-06 | 19.2k | 2026-09-21 | Wan-Video/Wan2.2 | match |
| Wan 2.2 TI2V-5B | <https://docs.comfy.org/tutorials/video/wan/wan2_2> | verified | 2026-12-06 | 19.2k | 2026-09-21 | Wan-Video/Wan2.2 | match |

## Recent refresh history

| When | Source | Tools | Checked | Updated | Warnings |
|---|---|---|---|---|---|
| 2026-12-06T01:27:46+00:00 | primary-source-audit-2026-12-06 | 24 | 16 | 16 | 0 |

---

### How to update this file

1. Read the primary source (vendor pricing/licence page, model card, repo).
2. Edit the entry in `registry/tools.json`; set `verified_at` to today and `confidence` to `verified`.
3. `python -m scripts.video_pipeline.cli registry refresh --github` (liveness + licence cross-check).
4. `python -m scripts.video_pipeline.cli registry render` and commit with the source links in the message.

CI runs the staleness gate daily; a stale primary tool fails the build rather than silently rotting.
