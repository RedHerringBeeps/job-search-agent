# Dry run results, 2026-11-18 (fictional example)

**Status: reviewed by Riley on 2026-11-19, all recorded.** Tailwind Traders is Strong and its CV
draft is in review. Riley answered both Maybes: Adventure Works → Strong, Litware → Skip. The four
Skips are confirmed. Everything is in [`decisions.jsonl`](decisions.jsonl).

## Input

3 `JobAlerts` emails (searches A, B, C+D), 18 Nov 06:10 to 18 Nov 06:40. They gave 9 job cards,
**7 unique postings** after deduplication on the canonical URL (Tailwind Traders arrived from both A
and B). None was in `seen.jsonl`.

Hand-off markers in `data/queue/2026-11-18/`: `intake.done` 05:31 · `triage.done` 05:32 ·
`fit.done` 05:47. Full descriptions came from the companies' public careers pages; nothing was
fetched from LinkedIn.

## Strong (proposed)

| Role | Why | Gaps | Source |
|---|---|---|---|
| **AI Automation Builder (Internal Tools), Tailwind Traders**, Springfield, hybrid | Internal, in the CIO's team: maps processes with Finance, People and Legal, builds AI agents with approval steps, owns them in production, measures hours saved and trains champions. Every must-have is shown on the Fabrikam work. | Agent frameworks in code and Okta Workflows (both nice-to-haves). No hours-saved figure on record, and the posting asks for it. | Careers page |

## Maybe (questions for Riley)

| # | Role | Question | Answer (2026-11-19) |
|---|---|---|---|
| 1 | **Business Systems Engineer, Adventure Works**, Springfield | Internal Salesforce-and-integrations role, close to your Northwind work, but 3+ years of production Python is a must-have. Apply anyway, with Python as the gap? | "Interested." → **Strong** |
| 2 | **Forward Deployed Automation Engineer, Litware**, remote `customer-facing` | Same building work, but at customer sites with up to 30% travel. Interested? | "No, I don't want to travel to customer sites." → **Skip** |

## Skip

| Role | Stage | Rule | Reason |
|---|---|---|---|
| AI Test Automation Engineer, Wide World Importers | triage | QA / test automation | Title: Playwright, AI-generated test cases. |
| Head of AI Transformation, Proseware | triage | Director / VP / Head of | Leads a team of eight. |
| Workflow Automation Specialist, Coho Winery | triage | Outside the commute area | Riverside, on-site, about 90 minutes away. |
| Automation Engineer, Data Platform, Woodgrove Bank | fit | Data engineering core | The title passed triage as ambiguous; the description is Airflow, dbt, Spark and SQL. |

## Learned

- **No rule proposed.** Litware is the first Skip for customer-site travel. One verdict is not a
  pattern, so it is recorded as an example in `fit-rules.md` and as a fact in
  `candidate-facts.md` (Riley approved both). If two more customer-facing roles with travel come
  through, job-memory will propose moving "customer-facing with travel" from *Tag* to *Hard no*.
- **Search C** produced the only Python-heavy role. Not a pattern yet; watching.

## Cost (illustrative)

| Stage | Tier | Tokens in / out | Cost |
|---|---|---|---|
| intake + triage | cheap | 9.8k / 1.1k | $0.01 |
| fit + memory | mid | 31k / 4.2k | $0.16 |
| CV tailoring (Tailwind) | strong | 48k / 9.5k | $0.95 |
| **Total** | | | **$1.12** (month to date: $14.30) |
