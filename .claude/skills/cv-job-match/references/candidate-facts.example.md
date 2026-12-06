<!--
Template for references/candidate-facts.md. Copy it to that name (git-ignored) and fill it in.
A filled-in example for a fictional persona: examples/persona/candidate-facts.md.

Why this file exists: the agent may only write what is true. This file is the verified evidence
inventory that every CV claim, interview answer and fit judgment traces back to. It holds more
than the CV does (projects, numbers and their method, tools only evaluated) and, just as
important, what is NOT true, so the agent never drifts into a flattering guess.

Rules for the agent:
- Read this file before every review or tailoring run.
- Add a fact only with a date, and only after the user says yes.
- Never delete a "Not true" line without the user's say-so.
- An unknown stays TO CONFIRM and becomes a question, never an assumption.
-->

# Candidate facts: <Full Name>

The verified evidence inventory. Every CV claim has to trace to a line here or on the CV itself.
- **Status tags:** `confirmed <date>` (the user said so), `evidence` (seen in their repos or files),
  `CV` (on the current CV, not re-checked), `TO CONFIRM` (unknown: ask, don't assume).
- **How it grows:** add facts only with a date, and only after the user says yes.

Last reviewed: <YYYY-MM-DD>.

---

## Identity and preferences

- Email · phone · city · LinkedIn · portfolio / GitHub `confirmed <date>`
- Languages and levels `confirmed <date>`
- **Target roles:** what they want (e.g. internal automation, hands-on, no pure people management)
  and what is only a maybe (e.g. customer-facing). Must match `config/fit-rules.md`.
- **Location and work mode:** where they can commute, office days they prefer.
- **Availability:** notice period, and the exact phrasing to use in interviews.
- **CV style preferences:** e.g. outcome-first one-line bullets, two pages are fine, voice
  (implied first person, past tense for past roles).
- **Code, stated honestly:** what they write unaided, what they write with an AI assistant, what
  they can read but not write. Give the exact CV wording to use, and what never to write.
- **Headline and summary variants** per role family, each approved with a date.

## Experience

One section per role, newest first. For each:

### <Employer> — <exact title> · <Mon YYYY> – <Mon YYYY | Present> `CV`
- What the company does and its size, in one line.
- **Scope:** systems owned, departments served, budget, team.
- **Built / owned** (one bullet each): what it does, who uses it, the outcome.
  - Numbers with their **period and method** (e.g. "~3,000 hours a year, modelled as runs ×
    minutes saved; ops team's estimate"). Mark derived numbers `derived — confirm`.
  - Engineering choices worth an interview answer (fallbacks, approval gates, monitoring).
- **Evaluated, not built:** POCs and what they tested.
- **CV wording preferences** for this role, with dates.
- Open questions: `TO CONFIRM`.

## Personal projects

- Name, link, what it does, and what actually runs today. "Claim only what runs."

## Education and certifications

- Program name, institution, years. Note which ones stay off the master CV and when to add them
  back.

## Not true — don't claim

Explicit negatives the agent must respect. Examples of the kind of line that belongs here:
- No degree. / No people management or direct reports.
- <Tool>: evaluated through a POC only, no production use.
- <Tool>: never used, at any employer `confirmed <date>`.
- Revenue impact: none recorded.

## Change log

- <YYYY-MM-DD>: what was added or changed, and why.
