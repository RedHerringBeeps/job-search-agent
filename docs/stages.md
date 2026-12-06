# Pipeline stages

Each stage is a skill with the sections **In / Out / Procedure / Pitfalls / Verify**. Every skill
repeats the guardrails from `AGENTS.md`. Worked examples of each stage's output are in
[`../examples/`](../examples/).

## Core pipeline

### job-intake: collect and dedupe
*Tier: cheap.*
- **In:** the Gmail job-alert label (last 24 hours), `config/watchlist.yaml`, `data/seen.jsonl`.
- **Out:** `data/queue/<date>/intake.jsonl`, one record per new posting:
  `{job_id, title, company, location, url, searches, email_ids, first_seen}`; then `intake.done`.
- **Procedure:** `scripts/gmail_intake.py` reads the labelled messages, splits each alert into job
  cards, resolves tracking links to the canonical job URL and records which saved search sent it.
  Watchlist companies are read from their public careers page or ATS feed (Greenhouse, Lever,
  Ashby, Comeet), detected once at setup. Anything already in `seen.jsonl` is dropped.
- **Pitfalls:** the same job arrives from several alerts. Dedupe on the canonical URL and keep the
  alert letters as a `searches` list. Alerts carry truncated text; the full description is
  fetched in job-fit, not here.
- **Verify:** every record has a resolvable URL and a company; none is already in `seen.jsonl`.

### job-triage: the cheap drop pass
*Tier: cheapest.*
- **In:** `intake.jsonl`, the hard-no list in `config/fit-rules.md`.
- **Out:** `triaged.jsonl` (survivors); drops go to the `Skipped` tab and `decisions.jsonl` with
  the rule that fired; then `triage.done`.
- **Procedure:** title, company, location and work mode only, with no description fetch. Drop only
  what a hard-no rule names from these fields alone.
- **Pitfalls:** an "AI" title can hide a QA role, and the reverse. When the title alone is
  ambiguous, pass it through. A wrong Skip costs a job; a wrong pass costs a few tokens.
- **Verify:** over a sample of known postings, the user reviews the Skipped tab and no good job
  was dropped.

### job-fit: the judgment call
*Tier: mid.*
- **In:** `triaged.jsonl`, the full description from the public posting, `config/fit-rules.md`,
  recent examples from `decisions.jsonl`.
- **Out:** `fit.jsonl` with bucket, a one-line reason, tags (`internal` / `customer-facing`,
  `lead-ok`, `on-site`), matched requirements and gaps; then `fit.done`.
- **Procedure:** fetch the description, check must-haves and hard-nos, compare against the
  candidate's strengths, and assign a bucket with a reason a person can argue with. For a Maybe,
  write the specific question to `pending.jsonl` ("internal role, but 60% is BI dashboards:
  interested?").
- **Pitfalls:** don't reward buzzword density, and don't turn this into a score. If part of the
  posting couldn't be fetched, say so instead of judging half a description.
- **Verify:** on a 20-job sample, the user agrees with at least 80% of the buckets; the
  disagreements become examples for job-memory.

### job-memory: the learning layer
*Tier: mid. Runs at the end of each run, and on demand.*
- **Owns:** `data/decisions.jsonl`, `config/fit-rules.md`, `config/searches.md`.
- **Procedure:**
  1. Append every decision: `{date, company, title, url, bucket, reason, rule, source}`. The user's
     verdicts are `source: user` and always win.
  2. Three or more Skips with the same cause become a *proposed* rule, citing the example jobs.
  3. What Strong jobs share becomes a proposed must-have or keyword.
  4. Recurring junk from one saved search suggests a `NOT` term; good jobs that arrived only from a
     careers page suggest a missing keyword. Proposals are written as old query → new query → why,
     for the user to paste into the alert by hand.
  5. Apply a proposal only after the user says yes, with the date and reason.
- **Pitfalls:** one rejection is not a pattern. Keep `fit-rules.md` short; condense rather than
  append forever. Never store a rule that contradicts an explicit instruction from the user.

### job-answer: capture the user's replies
*Tier: cheap.* Matches a free-text reply to the numbered question in the digest, updates the bucket
and Sheet row, and records the user's reason verbatim. If the reply is ambiguous, ask once; never
guess a verdict into the log.

### cv-tailor: gaps and a tailored CV
*Tier: strong. Strong jobs and approved Maybes only.*
- **In:** the master CV, `candidate-facts.md`, the description, the gaps from job-fit.
- **Out:** `cv/tailored/<company>-<date>/cv.md` and the PDF, a review in `cv/reviews/`, and a short
  learning list (what to learn, roughly how long).
- **Procedure:** the `cv-job-match` skill. Two passes: draft, then a fresh-eyes review of the draft
  against the posting for missed keywords, generic phrasing and any claim the facts don't support.
  Only text between the editable markers changes. Render with `cv/render.py`; two pages at most.
- **Verify:** extract the PDF text and check the top requirement keywords are there; diff against
  the master and confirm nothing changed outside the markers.

### company-brief
*Tier: cheap.* Three lines from recent web sources: what the company does, its size and stage, and
why the role might suit the candidate. If facts conflict or are thin, say so.

### job-daily: the orchestrator
Runs the stages in order, writes the Sheet rows, runs job-memory, sends the digest and appends the
token cost to `data/costs.csv`. Cron runs start in a fresh session, so every stage must be
self-contained. Digest shape:

> **2 strong, 2 maybes, 5 skipped** (9 new)
> **Strong**: company · title · one-line why · gaps · Sheet row · CV link
> **Maybes**: numbered questions to reply to
> **Learned**: proposed rule or search changes
> **Cost**: today, month to date

## On demand

- **company-deep-dive** (strong): funding and runway, layoffs, leadership churn, public reviews,
  how long roles stay open; ends with a recommendation and questions to ask them.
- **ghost-job-check** (mid): repost frequency, how long it's been live, the same role on several
  boards with different dates, agency reposts. A likelihood with the evidence.
- **interview-prep** (strong): likely questions, true stories from the facts file, honest answers
  to the gap questions, and questions to ask.
- **interview-debrief** (strong): from a transcript, what went well and what to practise; appends a
  line to a running patterns file so recurring weaknesses show up.
- **followup-nudge** (cheap): finds applications and interviews with no reply after N days and
  drafts a follow-up for the user to send.
- **weekly-digest** (mid): bucket counts, which searches produced the good jobs and which produced
  noise, trending titles and skills, pending proposals.

## The tracker Sheet

`Jobs` and `Skipped` tabs; the columns are listed in `config/sheet.example.yaml`. Status values:
New → Applied → Interviewing → Offer / Rejected / Passed.
