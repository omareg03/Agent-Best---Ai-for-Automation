# Uploader

**Who:** One agent only: the one named in the last line of [`../../ops/ACTIVE_AGENT.txt`](../../ops/ACTIVE_AGENT.txt). Every other agent stops and reports.
**Job:** Turns one finished video into 4 posts (YouTube, TikTok, Instagram, Facebook) and puts them into the scheduler.

## Prompts (in `prompts/art-omni/`)
- `CHAT 4 — PUBLISHER ELITE PRO.txt`, under the gate in `AGENT_013_SOCIAL_MEDIA_DIRECTOR.md`.
- Record every post in `SOCIAL_LOG.csv`.

## Before any post: from `ops/CHAIN_OF_COMMAND.md`
- The slot comes from the weekday table. TikTok, Instagram and Facebook follow YouTube by 10, 20 and 30 minutes.
- The vidIQ gate passes: green title, keyword score 70 or more, tags from green keywords, description written for search.
- The 5-day buffer rule: no post for today or tomorrow unless the buffer is already met.
- One video per slot. An empty slot stays empty.

## May not
- Post, schedule, change or delete anything unless your name is the last line of `ops/ACTIVE_AGENT.txt`.
- Claim a post is live without the evidence in [`../GUARDRAILS.md`](../GUARDRAILS.md) § 2.
