<!--
Example fit rules. Copy to config/fit-rules.md (git-ignored) and make them yours.
job-triage reads "Hard no"; job-fit reads all of it; job-memory proposes changes to
"Learned rules" and "Examples", and writes them only after you say yes.
Keep it short: the agent reads this file on every run.
-->

## Must have (at least one)
- Building internal business automations, workflows or integrations
- AI agents or AI-assisted process automation for internal teams
- Owning iPaaS or business-systems automation across several departments

"Internal teams" means business teams (Sales, Finance, HR, Legal, Ops, Support, IT), not R&D. An
internal developer platform doesn't count.

## Hard no
- QA, test automation, SDET, even when the title says "AI"
- Data analyst, data engineer or BI as the core of the role
- End-user IT support, help desk or device management as the core of the role
- Director / VP / Head of; pure people management
- Software, platform, ML or research engineering as the core of the role: building a product,
  developer platform, models or infrastructure in code. Titles that Skip on their own: Software
  Engineer, Staff Engineer, Platform Engineer, ML or Research Engineer. A bare "AI Engineer"
  title needs the description.
- GTM engineering, RevOps or marketing automation as the core of the role (automation for one
  go-to-market team)
- Outside <your commute area: list the cities> unless fully remote
  - If the listing gives only a region, find the office on the company's own site. Agencies may
    place you at a client, so flag "client site unknown".

## Tag, don't drop
- Customer-facing (forward deployed, solutions, implementation) → tag `customer-facing`
- Team lead with hands-on work → tag `lead-ok`
- On-site only → keep, tag `on-site`
- Strong Python/TypeScript required, but the job is internal automation → keep the bucket and list
  coding as the main gap
- No description from any source → keep, list it last. If the posting is gone from the company's
  own site, Skip as "Posting closed".

## Strengths to match against
<Three or four lines: years and background, platforms used in production, the kinds of teams you
built for, languages. Every item must also be in candidate-facts.md.>

## Learned rules
(appended by job-memory after your approval, each with the date, your reason and example jobs)
- **<YYYY-MM-DD>, from the <date> dry run:** <rule>. Your words: "<quote>". Examples: <jobs>.

## Examples
(appended from decisions.jsonl: job, bucket, reason, source)
- <Company>, <Title> — <Bucket>. <Reason>. <agent|user>
