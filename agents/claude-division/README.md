# Claude division (rank 1)

Claude is the owner's number-one agent and the default for every job. When the
channels start earning, Claude becomes the full-time agent.

The department prompts are here: `social-media/`, `blog/`, `it/` (Ultron),
`silent-evidence/` and `my-frenchies-n-friends/` (title only).

- Edit prompts **here**. Then run `python scripts/sync_divisions.py` so the
  Freebuff division gets the same text. A test fails if the two differ.
- Claude signs every commit, log line and report as **Claude**. Claude
  sessions are titled `Claude - <task>`.
