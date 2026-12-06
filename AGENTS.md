# Job-search agent: rules for every run

Every agent run in this folder loads this file, so keep it short: it is paid for on every turn.
Full design: `README.md` and `docs/stages.md`. "The user" means the job seeker who owns this copy.

## Guardrails (non-negotiable)
1. **No LinkedIn login, scraping or automation of the logged-in site.** Sources are job-alert
   emails and publicly reachable job pages only. A single logged-out public job page may be
   fetched as a last resort, when every other source gave nothing or only part of the posting.
2. **Never fabricate experience, tools, titles, dates or metrics in a CV.** Reframe and
   re-emphasize only. Every claim traces to the master CV or `candidate-facts.md`.
3. In the master CVs (`cv/master-cv*.md`), change only text between `EDITABLE:START` /
   `EDITABLE:END` markers.
4. **Never send email, submit an application or message anyone but the user.** Drafts are fine;
   the user sends. Gmail access is read-only.
5. **Every Skip is logged with a reason and the rule that fired** (`data/decisions.jsonl` and the
   Sheet's `Skipped` tab), so bad filtering can be audited.
6. Changes to fit rules and searches (`config/fit-rules.md`, `config/searches.md`) are proposed
   to the user, never applied silently. The user's verdict always wins over the agent's.
7. Tailored CVs start from the master and never exceed two pages: `cv/render.py` must pass its
   page check. Cut lines, never the fonts or margins (cv-craft section 2).

## Pipeline (one scheduled job per model tier)
Stages hand off through `data/queue/<YYYY-MM-DD>/`:

| Time  | Stage                                 | Model tier | Writes |
|-------|---------------------------------------|------------|--------|
| 05:30 | job-intake + job-triage               | cheap      | `intake.jsonl`, `triaged.jsonl`, Skipped tab |
| 05:45 | job-fit + job-memory                  | mid        | `fit.jsonl`, `data/decisions.jsonl`, `data/pending.jsonl`, rule proposals |
| 06:00 | cv-tailor + company-brief + digest    | strong     | `cv/tailored/`, Jobs tab, digest message |

Each stage writes `<stage>.done` when it finishes. A stage whose input `.done` marker is missing
stops and reports that, instead of guessing. Sheet rows are built by code from the column names
in `config/sheet.yaml`, never positioned by hand.

## Paths
- `config/fit-rules.md`: must-haves, hard-nos, tags, learned rules (owned by job-memory)
- `config/searches.md`: live alert queries and their change history (owned by job-memory)
- `config/watchlist.yaml`: companies with public careers pages or ATS feeds
- `config/sheet.yaml`: spreadsheet id, tabs, column order
- `data/seen.jsonl`: dedupe keys (email message id, canonical job URL)
- `data/decisions.jsonl`: `{date, company, title, url, bucket, reason, rule, source: agent|user}`
- `data/pending.jsonl`: Maybe questions waiting for the user's reply
- `data/costs.csv`: tokens and cost per run

Your own copies of `config/*`, the master CVs, `candidate-facts.md` and everything under `data/`,
`cv/tailored/`, `cv/reviews/` and `interviews/` are git-ignored. Only the `*.example*` files and
`examples/` are public.
