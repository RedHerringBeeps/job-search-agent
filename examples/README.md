# Worked examples

One fictional run, end to end. **Riley Sample is not a real person**, and every company, posting,
number and date here is invented to show what each stage produces. Job ids are short and URLs
point at `example.com`; a real run has LinkedIn or ATS URLs.

| Stage | File | What it shows |
|---|---|---|
| Inputs | [`persona/candidate-facts.md`](persona/candidate-facts.md) | The verified evidence inventory, including what is *not* true |
| | [`persona/master-cv.md`](persona/master-cv.md) → [`Riley-Sample-CV.pdf`](persona/Riley-Sample-CV.pdf) | Master CV format: editable markers, labelled links, the stat-tile line |
| | [`postings.md`](postings.md) | The seven postings the run saw |
| job-intake | [`run-2026-11-18/intake.jsonl`](run-2026-11-18/intake.jsonl) | `scripts/gmail_intake.py` output: one record per unique posting, with the searches that found it |
| job-triage, job-fit, job-memory | [`run-2026-11-18/decisions.jsonl`](run-2026-11-18/decisions.jsonl) | Every decision with its reason; every Skip with its rule; the user's verdicts as `source: user` |
| | [`run-2026-11-18/pending.jsonl`](run-2026-11-18/pending.jsonl) | Maybe questions and the answers |
| Digest / dry-run report | [`run-2026-11-18/report.md`](run-2026-11-18/report.md) | What the user reviews: Strong, Maybe, Skip, what was learned, cost |
| cv-tailor | [`review/2026-11-18-tailwind-traders-ai-automation-builder.md`](review/2026-11-18-tailwind-traders-ai-automation-builder.md) | Requirement-by-requirement match, ranked fixes, keyword ledger, gap plan, interview risks |

Re-render the sample CV:

```sh
python cv/render.py examples/persona/master-cv.md Riley-Sample-CV
```
