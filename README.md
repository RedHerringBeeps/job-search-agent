# Job-Search Agent

A Claude-run agent that reads job-alert emails, filters them against written fit rules, sorts each
posting into **Strong / Maybe / Skip** with a reason a person can argue with, tailors a CV from a
master CV without inventing anything, and keeps a Google Sheet tracker. Every decision is logged,
and nothing is sent or applied for without the user's approval.

This is an anonymized, public copy of a personal project. All people, companies and postings in
[`examples/`](examples/) are fictional.

## What it does

- **Intake**: reads job-alert emails from a Gmail label (read-only) and public careers pages,
  splits them into postings and drops duplicates.
- **Triage**: a cheap first pass on title, company and location drops the obvious misfits
  (QA roles, wrong seniority, wrong city), logging the rule for each.
- **Fit**: reads the full public description and judges it against `config/fit-rules.md`:
  Strong, Maybe (with a specific question for the user) or Skip (with the rule that fired).
- **Memory**: appends every decision to `data/decisions.jsonl` and proposes rule or search
  changes when the same cause repeats. The user approves each change; the agent never edits
  rules silently.
- **CV tailoring**: for Strong jobs and approved Maybes, the
  [`cv-job-match`](.claude/skills/cv-job-match/SKILL.md) skill maps every requirement to evidence
  in the master CV and a facts file, then tailors the editable sections and renders a PDF.
- **Tracker**: writes rows to the Sheet's `Jobs` and `Skipped` tabs, built from the column names
  in `config/sheet.yaml`.

## Architecture

```mermaid
flowchart LR
  subgraph cheap["05:30 · cheap tier"]
    G["Gmail job alerts<br/>(read-only label)"] --> IN["job-intake<br/>parse + dedupe"]
    W["Public careers pages<br/>(watchlist)"] --> IN
    IN -- "intake.done" --> TR["job-triage<br/>title, company, location"]
  end
  subgraph mid["05:45 · mid tier"]
    FIT["job-fit<br/>full description vs fit rules"] --> MEM["job-memory<br/>decision log + proposals"]
  end
  subgraph strong["06:00 · strong tier"]
    CV["cv-tailor<br/>master CV + facts file"] --> BR["company-brief"] --> DG["digest"]
  end
  TR -- "triage.done" --> FIT
  TR -- "Skip + rule" --> SK[("Skipped tab<br/>decisions.jsonl")]
  FIT -- "Skip + rule" --> SK
  FIT -- "Maybe" --> PQ[("pending.jsonl<br/>question for the user")]
  FIT -- "Strong · fit.done" --> CV
  CV --> JT[("Jobs tab<br/>tailored PDF")]
  DG --> U(("User"))
  PQ --> DG
  U -- "verdicts, corrections" --> MEM
  MEM -. "proposed rule and search changes" .-> U
```

### Model tier per stage

Cost is controlled by giving each stage the cheapest model that can do it well, and by running the
expensive stages only on the jobs that survive.

| Stage | Tier (e.g.) | Reads | Why this tier |
|---|---|---|---|
| job-intake, job-triage | cheap (Haiku) | email text, titles, the hard-no list | Pattern matching on short fields; a missed drop is cheap, so ambiguous titles pass through |
| job-fit, job-memory | mid (Sonnet) | full description, fit rules, recent decisions | The judgment call: "AI automation" can mean internal workflows (fit) or QA with AI (not) |
| cv-tailor, company-brief, digest | strong (Opus) | master CV, facts file, posting, gaps | Writing that must stay truthful, and a fresh-eyes review of its own draft |

### Hand-off markers

Each tier runs as its own scheduled job, because agent runtimes usually pin one model per job.
The jobs share state only through files in `data/queue/<YYYY-MM-DD>/`:

- each stage writes its output (`intake.jsonl`, `triaged.jsonl`, `fit.jsonl`) and then an empty
  `<stage>.done` marker;
- the next stage starts only when its input marker exists. If it's missing, the stage stops and
  reports that, instead of guessing from a half-written file;
- if a stage fails, the digest still goes out, with a note saying what's missing.

Per-stage inputs, outputs, pitfalls and checks: [`docs/stages.md`](docs/stages.md).

## Guardrails

From [`AGENTS.md`](AGENTS.md), loaded into every run:

1. No LinkedIn login, scraping or automation. Alert emails and public job pages only.
2. Never fabricate CV content. Every claim traces to the master CV or the facts file; tools that
   were only evaluated never read as hands-on.
3. Only the sections between `EDITABLE:START` / `EDITABLE:END` markers in the master CV change.
4. Never send email, apply or message anyone. Gmail is read-only; the user sends.
5. Every Skip is logged with its reason and rule, so the filtering can be audited.
6. Rule and search changes are proposals; the user's verdict always wins.

## Status

- **Running today, supervised:** the Gmail intake script, triage and fit against the written
  rules, the decision log, CV review and tailoring with the `cv-job-match` skill, PDF rendering,
  and Sheet updates. Runs are started by hand in Claude Code and reviewed at each gate.
- **Designed, not yet scheduled:** the three cron jobs above with a morning digest, and the
  on-demand extras (company deep-dive, ghost-job check, interview prep and debrief, follow-up
  nudges, weekly digest). The design targets a cron-capable agent runtime such as Hermes Agent.

## Repo map

```
AGENTS.md, CLAUDE.md          guardrails and paths loaded into every run
.claude/skills/cv-job-match/  CV ↔ posting review and tailoring skill
  references/                 cv-craft, role archetypes, candidate-facts template
config/*.example.*            fit rules, alert searches, Sheet layout, watchlist
cv/render.py, template.css    Markdown CV → HTML → PDF (headless Chrome or Edge)
scripts/gmail_intake.py       job-alert emails → one JSON record per posting (stdlib only)
scripts/validate.py           privacy and structure checks; also run by the pre-push hook
docs/stages.md                per-stage specs
examples/                     a fictional persona and one worked example per stage
tests/                        unit tests for intake parsing and CV rendering
```

## Try it

Requirements: Python 3.9+, Chrome or Edge for PDF rendering, and Claude Code.

```sh
python -I -X utf8 scripts/validate.py
python -I -m unittest discover -s tests
python cv/render.py examples/persona/master-cv.md Riley-Sample-CV
```

To use it for your own search:

1. Copy each `config/*.example.*` file to the same name without `.example`, and
   `.claude/skills/cv-job-match/references/candidate-facts.example.md` to `candidate-facts.md`.
   Write your master CV as `cv/master-cv.md` (see [`examples/persona/master-cv.md`](examples/persona/master-cv.md)
   for the format). All of these copies are git-ignored.
2. Create job alerts for your searches, filter them into one Gmail label, and authorize a
   read-only Gmail token (`gmail.readonly`). Point `scripts/gmail_intake.py` at it with
   `--creds` or `GMAIL_TOKEN_FILE`.
3. Create the tracker Sheet with the tabs and columns in `config/sheet.yaml`.
4. Open the folder in Claude Code and ask for a dry run over the last few days of alerts.

## Publishing safely

The repo blocks its own leaks. `scripts/validate.py` fails on personal email addresses, phone
numbers, currency and salary figures, spreadsheet-style ids, long numeric ids, and any term in a
private, git-ignored `banned-terms.local.txt` (names of people, companies and employers that must
never appear). Hits are printed masked. The pre-push hook runs the same check over every commit
being pushed:

```sh
git config core.hooksPath scripts/hooks
```

In CI, the same list can come from a `BANNED_TERMS` secret.

## Credits

Design and build by Denis Polishuk ([portfolio](https://polishuk.net)). Related open-source
projects named in the design plan:
[ai-job-search](https://github.com/MadsLorentzen/ai-job-search) (drafter/reviewer split for CV
writing), [job-scout](https://github.com/gregorymm/job-scout) (fit rubric, "never invent
experience"), [claude-job-search](https://github.com/kevinpz/claude-job-search) (pipeline and
tracking) and [job-search-pack](https://github.com/nikhilvdev/job-search-pack) (interview prep).

## License

[MIT](LICENSE).
