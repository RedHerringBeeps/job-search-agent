# CV craft for automation and AI roles

The standards a CV is reviewed against. These rules are for experienced candidates applying to IT-plus-automation, AI-automation, agent-building and business-applications roles.

**Matching beats polish.** Strong CVs get rejected most often for being the wrong *kind* of CV for the posting, not for quality: an AI-led CV sent to an IT-titled role reads as the wrong person within a day, while an IT-first CV with the same facts passes the screen. Match the CV's identity to the posting's role family before anything else (sections 1 and 2).

## Contents
1. The six-second skim test
2. Structure
3. Bullets
4. Metrics
5. Red flags
6. ATS and format
7. Degree and education gaps
8. Local market notes (example)
9. The LinkedIn profile

---

## 1. The six-second skim test

A recruiter decides from the header, the summary and the first role whether to keep reading. Ask what they would conclude from those alone:
- Job family: does it read as the *posting's* family? IT engineer, AI / automation builder, or business-applications owner. The right answer depends on the role: an IT-titled posting wants an IT engineer who automates, not an automation builder who used to do IT.
- Seniority: hands-on senior, or a generalist?
- One memorable proof point: a number or a system they'd remember?

If the skim lands on the wrong job family, fix that before anything else. No bullet lower down can recover it.

**Role families and which master to start from.** Keep one master CV per family the candidate targets, all built from the same facts file:

| Posting's family | Start from | Headline |
|---|---|---|
| IT engineer, systems, IT ops, IT-plus-AI (any IT title) | `cv/master-cv-it.md` | An IT title that's true, e.g. "IT & Automation Engineer", or the posting's own IT title where true |
| AI solutions / automation builder, AI enablement | `cv/master-cv.md` | Mirror the posting's title family where true ("AI Solutions Builder", "AI Automation Builder"). Use "Engineer" only when the posting's title says Engineer and the CV backs it with real code |
| Business applications / SaaS owner | `cv/master-cv-it.md` | The posting's applications title where true; reframe the platform work as a portfolio (platforms administered, budget, vendors, access model) |

Open the summary with the same identity the headline names.

## 2. Structure

The structure for a 10+ year candidate:

1. **Header.** Name, a positioning headline, city, phone, email, and labelled links.
   - The headline names the posting's role family in words that are true (see the table in section 1). One headline per role family; never reuse an AI headline on an IT posting or the reverse.
   - The headline is positioning. Past job *titles* in the experience section stay exactly as they were.
   - The contact line ends with labelled links, not raw URLs: `[LinkedIn](https://…) · [Portfolio](https://…) · [GitHub](https://…)`. The phone and email stay as visible text.
2. **Summary, three lines.** Identity plus years, the strongest proof (a number plus a scope), and the differentiator (e.g. a security-first background). No adjectives like "passionate" or "results-driven".
   - **Key numbers strip:** the line under the summary that starts with "> " renders as stat tiles. Up to four numbers, each from the facts file, matching the role family. Keep each label under six words.
3. **Skills, grouped: capabilities first, then tools.** A skills section of vendor names alone ("AI: OpenAI, Gemini") undersells a senior candidate. Each group should say what they can do, e.g. "AI agent design with human approval gates", "process mapping and discovery", and only then which tools.
   - Suggested groups for this field: *AI & agents · Automation & integration · Code · Process & enablement · Platforms & tools · Business systems · Security & IT · Languages*.
   - **Include a code line** even when the posting doesn't ask for code: a CV with no language at all reads as non-technical. State it exactly as the facts file does (e.g. "AI-assisted JavaScript for custom workflow steps", "Python scripts for data clean-up"). Never inflate it to "strong JavaScript" or "Node.js developer".
   - Mark evaluated tools as "evaluated", but say what the evaluation was when it was hands-on (e.g. a POC that rebuilt one production flow on the other platform). No self-rating bars.
   - Every Skills item should be backed by a bullet, or be a tool the facts file ties to an employer. Delete items nothing backs.
4. **Experience,** reverse chronological.
   - Current and recent roles: four to six bullets each, seven at most on a tailored CV. The masters hold more bullets, as a pool to choose from.
   - Older roles: 2–3 bullets each, every one a result or a scope. Cut tool trivia, but don't collapse roles into one-liners just to save space.
   - **No growth lines.** Lines like "…which led to managing IT at the next company" or "laying the groundwork for…" read as filler or junior. Use the space for a second real achievement. The career story belongs in the summary and in interviews.
   - Concurrent roles (e.g. consulting alongside employment): show both. Mark part-time if true, because interviewers will ask.
5. **Projects.** Work that isn't attached to an employer, or that has a public demo or repo. A public portfolio goes first: it answers the "nothing to show" objection.
   - Portfolio work built outside an employer must never look like employer material: describe it on its own merits ("original", "built with error alerts and an audit trail"), never as "in production at <employer>", "proven" or "deployed", and never tie it to a past employer.
   - Link the project title and its repo with labelled links, as in the header.
6. **Education and certifications.** Name the program, not just the institution.
7. **Languages.**

Length: two pages at most. One page is not required at ten or more years. Never cut substance just to fit one page; every line has to earn its place, but two full pages is normal.

**Two-page limit.** The master CV is the reference for every tailored CV (content, design, links, key numbers), and a full master already fills two pages. A tailored CV is never longer than two pages.
- Tailor by swapping, not adding: every line added or lengthened replaces or shortens one that matters less for this role.
- `cv/render.py` checks the length on every render: over two pages it exits with code 2 and prints how full the last page is. Never send, upload or share the PDF from a failed render.
- Cut words, not the design: never shrink fonts, spacing or margins in `template.css` to make a CV fit, and don't raise `CV_MAX_PAGES` unless the user asks.
- What to cut, in this order (the top third stays intact: headline, summary, key numbers, the first role's top bullets):
  1. Skills groups and tools the posting doesn't ask about.
  2. The oldest roles: shorten the bullet or keep the heading only. Never drop a role; that leaves a gap in the dates.
  3. The bullets in recent roles that matter least for this role.
  4. Projects: shorten each entry to one line, keeping the links.
  5. Long bullets: shorten them to one line where the meaning survives.
- After a render that passes, check that no heading sits alone at the bottom of page 1.

## 3. Bullets

**Altitude first.** A senior CV states what changed, for whom, and how much, in one line. It doesn't explain how. Leave the mechanism (models, step counts, edge cases, which field got translated) for the interview. A bullet that states a result invites the question; a bullet that explains the solution kills the curiosity and reads robotic. Cut minor details even when they're true: every bullet should be something worth being proud of across the whole role.

**The formula:** outcome + what + scope. One line, two at most.

| Weak | Why | Strong pattern |
|---|---|---|
| Responsible for automation of HR processes | A duty, not a result | Cut new-hire provisioning from days to hours |
| Leveraged AI to improve efficiency | It says nothing about what the AI did | Built AI agents that qualify leads and draft replies for Sales |
| Added an LLM step that classifies requests by intent, language and urgency, then routes them to 4 queues via webhooks | Mechanism, not result | Cut first-response time on support requests by [X] with AI triage |

**Variety.** Don't start every bullet with "Built". Mix owned, cut, replaced, drove, launched, turned, evaluated. Group related wins (e.g. several AI agents) into one bullet instead of one bullet each.

**Interview prep, not bullet content:** for each AI claim, be ready to say what the model does, where it sits, the guardrail, and the outcome. For each agent: its goal, tools, approval gates and monitoring. For production ownership: how failures reach you and how fast you fix them. These answers go in the report's Interview risks section, not on the CV.

**Verbs:** built, designed, shipped, replaced, cut, automated, integrated, migrated, evaluated, selected, owned, monitored, trained. Avoid: helped, assisted, participated, was responsible for, utilized, leveraged.

**No hedged ownership.** "Helped choose", "co-administered", "with IT" and "together with" make every claim read smaller. State the scoped fact instead: what the candidate personally did, naming the partner team only when it explains the scope ("ran the evaluation of three LLM platforms for the company-wide rollout"; "administered it alongside IT: SSO, permissions, connectors"). Never overclaim to remove a hedge: if the facts file says they took part, say what their part was.

**Every AI bullet carries a number or a scope** (users supported, departments, product lines, workflows). "Substantial time", "hours back" and "many hours" are not outcomes; cut them if there's no figure. Put the strongest hard number in the first three bullets of the role, not the last.

## 4. Metrics

- **Value over volume.** Hours saved, cost avoided, errors removed and cycle time beat runs, tasks and automation counts. Volume is fine as supporting scope, never alone.
- **State the period.** Annual or cumulative? Since when? An interviewer will ask.
- **Have a method.** Know how "hours saved" was measured, e.g. task time × frequency, before and after. Have the answer ready.
- **One consistent set.** Never mix numbers from different periods or scopes on the same CV.
- **Derived numbers.** Converting hours to FTE (about 1,800–2,000 working hours per FTE-year) or to money makes the value legible to business readers. Show the assumption, and use it only with the candidate's agreement.
- **Revenue.** Claim revenue impact only with a real link, e.g. faster lead routing that raised conversion. Postings that ask for "revenue gains" are fishing; don't bluff.
- **Measured vs. modelled.** Rank metrics by how well they hold up under "how do you know?":
  1. money with an outside anchor (a vendor quote avoided, a licence cancelled);
  2. counts from a system (runs, records, tickets);
  3. modelled savings (hours estimated from volume × minutes).

  Lead with the first two. State modelled savings as an order of magnitude ("thousands of hours a year"), not a precise figure, and prepare the method as an interview answer. A precise number with no method reads as inflated to automation hiring managers. An order of magnitude plus a clear method reads as rigor.

## 5. Red flags

Call out each one you find:
- An exported LinkedIn PDF used as the CV. It has a two-column sidebar, auto-selected "Top Skills", "Page 1 of 3" footers and paragraph-length bullets.
- An AI-flavored title with no AI-specific bullet underneath.
- A tool soup: a list of names with no outcomes.
- Vanity or volume-only metrics, or conflicting numbers.
- Vague soft bullets: "gained mentorship from…", "developed a mindset…", "…which led to…", "laying the groundwork for…" with no result. Replace them with a real achievement, or cut them.
- A headline that doesn't match the posting's role family, or says "Engineer" when nothing on the CV backs it.
- Hedged ownership: "helped", "co-administered", "together with".
- A thin current or concurrent role with no month in its dates (e.g. "2026 – Present"): it reads as gap cover. Give the month and two bullets that name what was built.
- Decade-old support or sysadmin detail taking more space than the current target work.
- Education entries with no program name, e.g. "Training Center · 2016–2017".
- Inconsistent date formats, unexplained overlaps, or gaps.
- More than two pages.
- First person ("I built…"), and buzzwords: synergy, cutting-edge, passionate, ninja.
- Missing contact basics: phone, city.

## 6. ATS and format

Common applicant tracking systems: Greenhouse, Lever, Workday, Ashby and Comeet.
- Single column. Standard headings (Summary, Experience, Skills, Education). Real text, not an image. No tables, text boxes, headers or footers holding key information.
- **The template** (`cv/template.css`): navy header band, Red Hat Display / Red Hat Text, accent marks, stat tiles. All of it is ordinary text in one column, and the PDF extracts in reading order (check with pypdf). Rendering needs network access for the Google Fonts; `cv/render.py` finds Chrome or Edge on macOS, Windows or Linux (override with `CV_CHROME`). After rendering, `render.py` checks the page count itself (see section 2, two-page limit); also check that no heading is stranded at a page bottom.
- Consistent dates, e.g. "Jan 2022 – Present".
- Put keywords in context: a tool named inside a bullet counts more with humans than one that appears only in the skills list. Use the posting's exact spelling where it's true.
- File name `Firstname-Lastname-CV.pdf`. Keep a .docx version for portals that parse it better.

## 7. Degree and education gaps

When a posting lists a degree and the candidate has none:
- Don't hide the Education section, and don't blur it. List the programs and certifications with their real names.
- Put Education after Experience, so ten or more years of results are read first.
- Treat the degree as a recruiter-screen risk, not an automatic disqualifier. Experienced candidates are often considered without one, but it isn't guaranteed. A referral or a direct note to the hiring manager reduces the risk most.
- Prepare a one-sentence answer for the screen that points to evidence, not an apology.

## 8. Local market notes (example)

Adapt this section to the candidate's market.
- Write the CV in English unless the posting says otherwise. No photo, ID number, age or marital status.
- Where national or military service is common, one short line for it is normal; technical roles in it carry weight.
- List every language with its level. Multilingual candidates stand out at international companies.
- Referrals carry real weight. Suggest looking for one when the fit is strong and there's a screen risk.
- Check the work model (hybrid, on-site, remote), the location and the commute against the candidate's preferences in the facts file.

## 9. The LinkedIn profile

Recruiters check LinkedIn after the CV, so the two must agree.
- The headline matches the CV's positioning headline.
- The top skills shown on the profile, and in its PDF export, should be the target skills, not legacy ones. Update them on the profile itself.
- Use Featured for demos, case studies or repos.
- Job titles and dates must match the CV exactly.
