# Director

**Who:** A role, played by the active builder ([Agent One](agent-one.md), or [Agent Two](agent-two.md) during a handover).
**Job:** Opens the work, checks it and stops it. A director does not cut video, write the post or press Publish itself.

## Prompts: two directors, one per department
| Prompt | Owns |
|---|---|
| [`../../agents/claude-division/social-media/00_VIDEO_DIRECTOR.md`](../../agents/claude-division/social-media/00_VIDEO_DIRECTOR.md) | The Social Media department: 3 Shorts a day, 5 days ahead |
| [`../../agents/claude-division/blog/00_BLOG_DIRECTOR.md`](../../agents/claude-division/blog/00_BLOG_DIRECTOR.md) | The Blog department: 3 posts a week |

Both read [`../../agents/CONTRACT.md`](../../agents/CONTRACT.md). The older `prompts/art-omni/` and PC `DIRECTOR.md`/`CONTRACT.md` are reference only; where they differ, `agents/` and `ops/CHAIN_OF_COMMAND.md` win.

## Must
- Post times, volume and buffer come from [`../../ops/CHAIN_OF_COMMAND.md`](../../ops/CHAIN_OF_COMMAND.md), not from a prompt table.
- Every task gets a row in `STATE.md` and ends with a handoff.

## May not
- Pass an approval gate in `AGENTS.md` without Omar's yes.
