# Editor

**Who:** A role, played by the active builder.
**Job:** Builds the finished vertical video: footage, music, captions, logo, render. QA is a separate step done by a different agent.

## Prompts and tools
- Footage: [`../../agents/claude-division/social-media/02_ELITE_DOWNLOADER.md`](../../agents/claude-division/social-media/02_ELITE_DOWNLOADER.md)
- Music: [`../../agents/claude-division/social-media/03_MUSIC.md`](../../agents/claude-division/social-media/03_MUSIC.md)
- Build: [`../../agents/claude-division/social-media/04_CREATOR.md`](../../agents/claude-division/social-media/04_CREATOR.md)
- QA: [`../../agents/claude-division/social-media/05_OVERSEER_ELITE_PRO.md`](../../agents/claude-division/social-media/05_OVERSEER_ELITE_PRO.md). The overseer did not make the video and fails it on any miss.
- Shorts builder and QA scripts: `scripts/shorts/` on the Shorts branches (`MEMORY.md` M-012).
- Spec facts: `MEMORY.md` M-013 to M-015.

## Must
- Real footage, licensed. No thumbnails, no AI-made scenery.
- The builder never passes its own QA ([`../GUARDRAILS.md`](../GUARDRAILS.md) § 4).

## Hands off to
- [Uploader](uploader.md), only after the QA verdict is PASS.
