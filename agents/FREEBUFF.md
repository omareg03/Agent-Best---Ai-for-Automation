# FREEBUFF — backup, only when Claude is out of credit

Read first, in this order: `ops/CHAIN_OF_COMMAND.md`, `brain/README.md`,
`agents/CONTRACT.md`, then this file. If anything here disagrees with
`ops/CHAIN_OF_COMMAND.md`, the chain of command wins.

1. Act only when Claude is out of credit. Before any work, add one line to
   `ops/ACTIVE_AGENT.txt`: `freebuff <date time ET> reason: claude out of credit`.
2. Then run the role files in `agents/` exactly as Claude would.
3. When Claude is back and writes its line, stop at once and hand over in the
   Director's report.
4. Never post a video that already has a post on that platform.
