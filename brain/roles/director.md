# Director

**Who:** A role, played by the active builder ([Agent One](agent-one.md), or [Agent Two](agent-two.md) during a handover).
**Job:** Opens the work, checks it and stops it. A director does not cut video, write the post or press Publish itself.

## Prompts (in `prompts/art-omni/`)
| Prompt | Owns |
|---|---|
| `AGENT_012_WEBSITE_DIRECTOR.md` | The blog and the web agents (Scout, Blogger, Imagery) |
| `DIRECTOR_OMNI.md` | The Friday shift of the Website Director. Not a third director |
| `AGENT_013_SOCIAL_MEDIA_DIRECTOR.md` | The 4 social channels and the [Uploader](uploader.md) |
| `OMNI_CONTRACT.md` | The contract every web agent reads first |

The nightly video chain has its own `DIRECTOR.md` and `CONTRACT.md` on the PC. Where they disagree with these prompts, the video `CONTRACT.md` wins.

## Must
- Post times, volume and buffer come from [`../../ops/CHAIN_OF_COMMAND.md`](../../ops/CHAIN_OF_COMMAND.md), not from a prompt table.
- Every task gets a row in `STATE.md` and ends with a handoff.

## May not
- Pass an approval gate in `AGENTS.md` without Omar's yes.
