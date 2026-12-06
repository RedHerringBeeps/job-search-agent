# Job search

Claude Code loads this file in this folder. The guardrails and paths in `AGENTS.md` apply to every
session; the scheduled pipeline it describes is the target design (see "Status" in `README.md`).

@AGENTS.md

## Working with the user
- Short answers: summary first, details on request.
- Check in at every phase gate, and before writing anything to the Sheet.
- Never read `.env` values or OAuth token files; check key names only.
- Nothing gets sent, applied for or posted without the user's approval.
- When a run raises a question that the facts file can't answer, ask; never assume either way.
