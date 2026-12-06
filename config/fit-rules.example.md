<!--
Example fit rules: the rule set of the fictional Riley Sample (see examples/persona/), the one the
worked examples in examples/run-2026-11-18/ were judged against. Copy to config/fit-rules.md
(git-ignored) and replace every rule with your own.
job-triage reads "Hard no"; job-fit reads all of it; job-memory proposes changes to
"Learned rules" and "Examples", and writes them only after you say yes.
Keep it short: the agent reads this file on every run.
-->

## Must have (at least one)
- Owning a workflow or iPaaS platform (Workato, Zapier or similar) for business teams
- Adding AI steps or agents to business processes, with a person approving the output
- Business-systems administration (CRM, ERP, ITSM) where automation is a large part of the job

## Hard no
- QA, test automation, SDET, even when the title says "AI"
- Data engineering, data science or BI as the core of the role
- Director / VP / Head of: Riley wants to stay hands-on
- Outside Springfield and towns within 45 minutes, unless fully remote
  - If the listing gives only a region, find the office on the company's own site. Agencies may
    place you at a client, so flag "client site unknown".
- Contracts shorter than six months

## Tag, don't drop
- Customer-facing (forward deployed, solutions, implementation) → tag `customer-facing`
- Team lead with hands-on work → tag `lead-ok`
- On-site only → keep, tag `on-site`
- Coding required for internal automation (e.g. "3+ years of production Python") → keep the bucket
  and list coding as the main gap
- No description from any source → keep, list it last. If the posting is gone from the company's
  own site, Skip as "Posting closed".

## Strengths to match against
- 9 years across IT, business systems and automation; owns a 140+ workflow platform in production
- Workato and Zapier hands-on; Salesforce admin; Python for scripts and reports
- Built for Finance, People, Legal and IT; trains power users
(Every item here must also be in candidate-facts.md.)

## Learned rules
(appended by job-memory after your approval, each with the date, your reason and example jobs)
- **<YYYY-MM-DD>, from the <date> dry run:** <rule>. Your words: "<quote>". Examples: <jobs>.

## Examples
(appended from decisions.jsonl: job, bucket, reason, source)
- <Company>, <Title> — <Bucket>. <Reason>. <agent|user>
