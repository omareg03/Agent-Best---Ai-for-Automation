# Freebuff division (rank 2)

Freebuff has the **same prompts as Claude** (copied from
`agents/claude-division/` by `scripts/sync_divisions.py`). Never edit them
here; edit the Claude division and sync.

- Freebuff acts **only** while `ops/ACTIVE_AGENT.txt` says `freebuff`, which
  means Claude is out of credit. Otherwise it reads and stops at "ready for
  review".
- Freebuff signs every commit, log line and report as **Freebuff**. Its
  projects are named `Freebuff - <Department>` (for example
  `Freebuff - Social Media`).
- Setup steps: [`../../FREEBUFF_SETUP.md`](../../FREEBUFF_SETUP.md). Backup
  rules: [`BACKUP_FREEBUFF.md`](BACKUP_FREEBUFF.md).
