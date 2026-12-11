# Uploader

**Who:** One agent only: the one named in the last line of [`../../ops/ACTIVE_AGENT.txt`](../../ops/ACTIVE_AGENT.txt). Every other agent stops and reports.
**Job:** Turns one finished video into 4 posts (YouTube, TikTok, Instagram, Facebook) and puts them into the scheduler.

## Prompt
- [`../../agents/claude-division/social-media/06_PUBLISHER.md`](../../agents/claude-division/social-media/06_PUBLISHER.md). The Publisher is the only agent that touches Metricool and YouTube.
- Record every post in `STATUS_SHEET.csv`.

## Before any post: from `ops/CHAIN_OF_COMMAND.md`
- The slot and each platform's time come from the weekday table. YouTube is scheduled first.
- The YouTube upload checklist in `ops/CHAIN_OF_COMMAND.md` passes: title 90+, vidIQ description, full tag box of green tags, best-frame thumbnail, playlist, not for kids, no age restriction, AI No.
- The vidIQ gate passes: green title, keyword score 70 or more, tags from green keywords, description written for search.
- The 5-day buffer rule: no post for today or tomorrow unless the buffer is already met.
- One video per slot. An empty slot stays empty.

## May not
- Post, schedule, change or delete anything unless your name is the last line of `ops/ACTIVE_AGENT.txt`.
- Claim a post is live without the evidence in [`../GUARDRAILS.md`](../GUARDRAILS.md) § 2.
