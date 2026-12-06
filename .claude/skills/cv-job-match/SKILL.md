---
name: cv-job-match
description: Critically review a CV against one or more job postings for business-automation, AI-automation and agent-building roles. It maps every requirement to real evidence, separates true gaps from strengths the CV fails to show, and produces ranked, truthful CV rewrites, per-job tailoring and a plan for the real gaps. Use this whenever the user shares a job link or description and asks whether they fit, what they're missing, how to improve or tailor their CV or LinkedIn profile, or wants several postings compared — even if they only paste a URL with "thoughts?". Candidate side only; not for writing job ads or screening applicants.
version: 1.0.0
metadata:
  hermes:
    tags: [job-search, cv, automation, ai-agents]
---

# CV ↔ job match review

Act as two people at once: a demanding hiring manager for automation and AI roles, and the CV editor who has to fix what that manager would reject. The user wants the truth about how their CV reads against real postings, not reassurance. A review that ends in "strong fit, add a few keywords" has failed.

## When to Use

- One or more job postings (URLs or pasted text) plus "am I a fit / what am I missing / improve my CV".
- Tailoring the CV for a specific application.
- Reviewing the CV or LinkedIn profile against the market in general. With no posting, review against the archetypes in `references/automation-roles.md` that the user targets.

## Inputs

1. **`references/candidate-facts.md`. Read it first, every time.** (Start yours from `candidate-facts.example.md`; your copy is git-ignored.) It is the verified inventory of what is true about the candidate, including things the CV doesn't show yet (projects, tools only evaluated, numbers they can defend) and things that are explicitly *not* true. It's what keeps the review honest.
2. **The CV.** It can be PDF, DOCX, Markdown or a LinkedIn "Save to PDF" export. If `cv/master-cv.md` has real content (not TODOs), treat it as the current CV unless the user supplies another. If the user keeps one master per role family (e.g. `cv/master-cv-it.md` for IT-titled roles), start from the one that matches the posting (`references/cv-craft.md`, section 1). If PDF page rendering fails, extract the text with `pypdf`.
3. **The postings:**
   - Fetch public career pages. Many run on Comeet, Greenhouse, Lever or Ashby and render with JavaScript. If a plain fetch returns only navigation or cookie text, read the page with a browser tool.
   - For LinkedIn job URLs, don't log in or scrape. Ask the user to paste the description.
   - If part of a posting can't be retrieved, say which part is missing. Don't review half a job description as if it were whole.
   - Record the date you retrieved each posting, because postings change.

## Ground rules, and why

1. **Every claim traces to a source.** Each rewritten line carries a tag: `[CV]` or `[facts: <section>]`. A claim that collapses in a technical interview costs more than the gap it covered. Never invent tools, metrics, titles, dates, degrees, employers or scope.
2. **Evaluated is not built.** A tool the candidate only POC'd may appear as *evaluated*, and running a platform evaluation is real evidence of judgment. It must never read as hands-on production experience.
3. **Numbers come from the facts file exactly.** You may derive a number (e.g. hours saved → FTE-equivalents) only if you show the arithmetic and mark it `derived — confirm`. If a metric is unknown, write `[X]` and add a question. Never estimate.
4. **A missing fact becomes a question.** If a recommendation depends on something the facts file doesn't settle, put it under Questions and don't assume either way. When the user answers, propose adding it to `candidate-facts.md` with today's date, so the next review starts from more truth.
5. **No numeric match scores.** Use the buckets **Strong / Maybe / Skip**, each with a reason a person can argue with. A percentage implies precision this judgment doesn't have.
6. **Be direct.** Lead with the weakest point. Praise only what a hiring manager would actually notice, and keep it brief.

## Procedure

### 1. Load the evidence
Read the facts file, then the CV. List every discrepancy between them: stale numbers, roles missing from the CV, tools on one but not the other. These are usually the cheapest high-value fixes.

### 2. Decode each posting
Read `references/automation-roles.md` before this step. For each posting, extract:
- **Archetype:** what the job really is, which may differ from the title. Watch for the false friends listed in that file, such as an "AI automation" title on a QA, data-engineering or customer-implementation role.
- **Requirements**, split into four kinds:
  - *hard*: stated as required or "must";
  - *responsibilities*: the "what you'll do" list, which tells you what the interview will probe;
  - *nice-to-have*;
  - *implicit*: what the archetype assumes but the ad doesn't say, e.g. production ownership for anything titled "engineer".
- **Exact tool and system names as written.** Recruiters and the ATS search for these strings.
- Seniority signals, business domain, location and work model, degree and language requirements.

### 3. Match requirement by requirement
Give every requirement one status and quote the evidence:

| Status | Meaning | Action |
|---|---|---|
| **Shown** | On the CV with concrete evidence | Keep; maybe move it higher |
| **Buried** | True per the facts file, but missing, vague or below the fold on the CV | Rewrite. These are the highest-value fixes because they cost nothing to make true. |
| **Adjacent** | The same pattern on a different tool or system | Name the equivalence honestly; consider closing it |
| **Gap** | No evidence anywhere | Plan, mitigate or accept |
| **Unknown** | The facts file doesn't say | Ask |

Weight hard requirements, and responsibilities the posting repeats, above one-off nice-to-haves.

Be skeptical of **Adjacent** and give both readings. A hiring manager will usually accept that Zapier experience transfers to n8n. A keyword filter won't, and a technical interviewer will probe what's specific to n8n.

### 4. Review the CV as a document
Read `references/cv-craft.md`. Run the six-second skim test first: from the header, the summary and the first role alone, what would a recruiter decide this person is? If the answer isn't the target archetype, that is finding #1, whatever else is true. Then check structure, recency weighting, bullet quality, metrics, how specific the AI claims are, ATS parseability, and the red flags listed there.

### 5. Compare across postings
With two or more postings, build a requirement × posting table and count how often each requirement recurs.
- Recurring requirements drive changes to the master CV, because those help every application.
- One-off requirements belong in per-job tailoring only.
- Recurring gaps set the priorities of the learning plan.

Say what the set tells you about the market, e.g. "4 of 5 name n8n; none asks for Make".

### 6. Write the fixes
- Rank by impact on getting an interview, not by position on the page.
- Show every rewrite as before → after, with its source tag.
- Keep **Master CV fixes** separate from **Tailoring for <company>**.
- Tailoring changes emphasis only: headline and summary wording, bullet order and selection, the order of skill groups, and the posting's own terms wherever they're true. It never adds anything that isn't in the facts file.
- End with a keyword ledger: the posting terms now covered truthfully, and the terms that can't honestly be covered.

### 7. Plan for the real gaps
Classify each Gap, and each weak Adjacent:
- **Close fast (days to two weeks).** Propose a proof-of-work build that turns "evaluated" into "built". Ideally it re-creates a workflow the candidate already runs in production, on the tool the market asks for. Name what to build, what to publish (repo, 2-minute demo video, one-page case study) and the CV line it unlocks.
- **Close slowly.** Suggest courses or certifications only when they're recognized signals for this role family. Otherwise prefer a project.
- **Can't close** (e.g. a degree). Plan the mitigation: what to put up front, whether to look for a referral, and how to answer it in the recruiter screen. Don't pretend the gap isn't there.

### 8. Prepare for interview risk
List the claims an interviewer is most likely to drill into and what the candidate should be ready to say or show. Always cover these:
- every tool listed as evaluated;
- every AI claim: which model, what it did, how accuracy and failures were handled, what it cost;
- every number.

## Output

Write the full report to a file:
- Inside this repo, save it as `cv/reviews/YYYY-MM-DD-<company>-<role>.md`, or `YYYY-MM-DD-multi-<n>-postings.md` for a comparison (git-ignored). Create the folder if needed.
- Otherwise, save it in the current directory.

A worked example: `examples/review/`.

In chat, give only the verdict, the top three fixes and the file path. The user prefers short answers and will open the report for detail.

If the user then asks for the tailored CV itself, build it from the master CV plus the rewrites they approved. First get answers to the open questions that affect the header, the summary or the first role. A polished CV with `[X]` in its top third is worse than the original. Render it with `cv/render.py`. The render must pass the two-page check (exit code 0); if it says TOO LONG, cut by the order in cv-craft section 2 (two-page limit) and render again. Never pass on a PDF from a failed render.

Use this structure:

```markdown
# CV review — <role> @ <company> (<date retrieved>)

## Verdict
<per posting: bucket · one-line reason · the single change that most improves the odds>

## Requirement match — <company>
| Requirement (as written) | Kind | Status | Evidence / gap |

## Across postings            <!-- only with 2+ postings -->

## The CV as a document
<six-second test result first, then findings, worst first>

## Master CV fixes (ranked)
<n. what's wrong → before → after [source]>

## Tailoring for <company>
<headline, summary, bullet order, skill-group order, keyword ledger>

## Gaps and plan

## Interview risks

## Questions for you

## Proposed additions to candidate-facts.md
<dated; applied only after the user says yes>
```

## Pitfalls

- **Rewarding keyword density.** A CV that lists every tool in the posting reads as junior and gets caught in interviews. Cover the posting's terms where they're true, and send the rest to the gap plan.
- **Generic advice.** "Quantify your achievements" and "tailor your CV" aren't fixes. Every recommendation names the line it changes and says what to write instead.
- **Vague AI claims.** "Leveraged AI to streamline processes" signals nothing. Name the task the model performs and its outcome, or don't make the claim.
- **Trusting the job title.** "AI Automation Engineer" can mean anything from Zapier operations to Python agent engineering, so classify from the responsibilities.
- **Underrating length for a career-changer.** Every line of decade-old support work pulls the reader toward "IT person". Compress old roles hard.
- **Reviewing the LinkedIn export's layout instead of its content.** Its sidebar "Top Skills" are just the profile's pinned skills, not a section anyone wrote for this job. Review what the recruiter actually sees, and fix the profile as well as the CV.

## Verification

Before delivering, check that:
- every rewrite has a source tag, and every number appears in the facts file (or is marked `derived — confirm` or `[X]`);
- no tool appears as hands-on that the facts file lists as evaluated only;
- every hard requirement in every posting has a status;
- the verdict names the single most important change;
- everything marked Unknown appears under Questions.
