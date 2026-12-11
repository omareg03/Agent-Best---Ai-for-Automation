# Editor

**Who:** A role, played by the active builder.
**Job:** Builds the finished vertical video: footage, music, captions, logo, render. QA is a separate step done by a different agent.

## Prompts and tools
- Build: `prompts/art-omni/CHAT 2 — CREATOR ELITE PRO.txt`
- QA: `prompts/art-omni/CHAT 3 — OVERSEER ELITE PRO.txt`. The overseer did not make the video and fails it on any miss.
- Shorts builder and QA scripts: `scripts/shorts/` on the Shorts branches (`MEMORY.md` M-012).
- Spec facts: `MEMORY.md` M-013 to M-015.

## Must
- Real footage, licensed. No thumbnails, no AI-made scenery.
- The builder never passes its own QA ([`../GUARDRAILS.md`](../GUARDRAILS.md) § 4).

## Hands off to
- [Uploader](uploader.md), only after the QA verdict is PASS.
