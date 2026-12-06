# CV review — AI Automation Builder (Internal Tools) @ Tailwind Traders (retrieved 2026-11-18)

*Fictional example, produced by the `cv-job-match` skill for the sample persona. Inputs:
[`../persona/master-cv.md`](../persona/master-cv.md), [`../persona/candidate-facts.md`](../persona/candidate-facts.md)
and posting 7001 in [`../postings.md`](../postings.md).*

**Posting:** Tailwind Traders careers page, IT & Business Systems team under the CIO. Springfield,
hybrid (3 days). Retrieved in full.

## Verdict

**Strong.** An internal automation-builder role (archetype A with an F flavor: building plus
enablement) that matches the Fabrikam work requirement for requirement. The weakest point is
measurement: the posting asks for hours saved, and the CV has cycle times but no hours figure.
**Single most important change:** lead the Fabrikam role with the AI agents and their approval
steps, in the posting's words, instead of the platform-scope line.

## Requirement match

| Requirement (as written) | Kind | Status | Evidence / gap |
|---|---|---|---|
| 4+ years building business automations on an iPaaS (Workato, Zapier or n8n) | hard | Shown | Workato and Zapier since Mar 2021 (5+ years), 140+ live workflows `[CV]` |
| LLM-based workflows for internal teams (classification, extraction, drafting) | hard | Shown | IT triage (classification), NDA agent (extraction, drafting) `[CV]` |
| Experience with HRIS, finance or legal systems | hard | Shown | BambooHR, Sage Intacct, the NDA playbook `[CV]` |
| Clear communication with non-technical teams | hard | **Buried** | Power-user course and process work are true, but the summary doesn't say it `[facts: Fabrikam]` |
| Map processes and decide what to automate first | resp. | **Buried** | Done for every Fabrikam build; on the CV only as a skill `[facts: Fabrikam]` |
| Build AI agents and workflows with human approval steps | resp. | Shown | NDA agent (counsel approves), IT triage review queue `[facts: Fabrikam]` |
| Integrate SaaS through REST APIs and webhooks | resp. | Shown | Skills line; HubSpot-to-Salesforce sync `[CV]` |
| Own it in production: monitoring, error handling, fixes | resp. | Shown | Alert triage, error alerts, staging workspace `[CV]` |
| Measure hours saved and report them | resp. | **Unknown** | Cycle times are on record; hours saved are not `[facts: Fabrikam, TO CONFIRM]` |
| Train and support automation champions | resp. | Shown | 35 power users, 50+ team-built workflows `[CV]` |
| Python or JavaScript | nice | Adjacent | Python scripts, unaided; JavaScript read-only `[facts: identity]` |
| n8n | nice | Adjacent | Two-week POC and a home lab, not production `[facts: Fabrikam, projects]` |
| AI agent frameworks | nice | Gap | Agents built on Workato only; no code frameworks `[facts: not true]` |
| Okta Workflows | nice | Gap | Okta SSO and provisioning only `[facts: not true]` |

## The CV as a document

Six-second test: header, summary and first role read as an automation builder with real scope.
Good. Findings, worst first:
1. The first Fabrikam bullet is platform scope; the posting's core (AI agents with approvals) is
   bullets 3 and 4.
2. The summary never says who Riley works with; the posting repeats "non-technical teams" twice.
3. No hours-saved number anywhere, and the posting asks for it.

## Master CV fixes (ranked)

1. **Summary misses the stakeholder side** → before: "Strongest at turning messy cross-team
   processes into monitored, documented workflows…" → after: "Strongest at mapping processes with
   Finance, Legal and People teams and turning them into monitored workflows they can run
   themselves." `[facts: Fabrikam]`
2. **Hours saved:** add a figure only after Riley answers question 1. Until then, keep the cycle
   times. Never estimate one.

## Tailoring for Tailwind Traders

- **Headline:** keep "AI & Business Automation Builder" (it mirrors the posting's title family).
- **Bullet order (Fabrikam):** Legal NDA agent → IT triage → Finance close → People JML → platform
  scope → training → governance. AI agents with approval steps come first, as the posting does.
- **Reworded bullet:** "**Legal:** built an NDA intake agent with counsel approval on every
  output, cutting turnaround from 5 days to 2." `[facts: Fabrikam]`
- **Skill-group order:** AI & agents · Process & enablement · Automation & integration · Platforms.
- **Keyword ledger.** Covered truthfully: Workato, Zapier, n8n (as evaluated), LLM,
  classification, extraction, drafting, human approval, REST APIs, webhooks, monitoring, error
  handling, champions, HRIS. Not coverable: AI agent frameworks, Okta Workflows, hours saved
  (until confirmed).

## Gaps and plan

- **n8n (close fast, 1 week):** rebuild the NDA intake flow on the home-lab n8n with a code node
  and an approval step; publish the workflow and a two-minute demo. Unlocks: "Rebuilt a production
  Workato agent on n8n (personal project)".
- **Agent frameworks (close slowly, 3–4 weeks):** a small agent in Python with tool calling and an
  approval gate, on Riley's own data. Say "learning", not "experienced", until it exists.
- **Okta Workflows:** accept; the JML work is the honest adjacent answer.

## Interview risks

- The 70% routing figure: which model, how confidence is decided, what happens to the 30%, how
  accuracy is checked (the weekly spot-check of 20 tickets).
- The NDA agent: what it may not do on its own, and a time it got something wrong.
- "Evaluated n8n": what the POC tested and why Workato won.
- The 22% cost cut: from invoices, year over year, with volume up.

## Questions for you

1. Does Finance or IT have an hours-saved estimate for the close or the triage? (Affects fix 2.)
2. Have you used Okta Workflows at all, even in a sandbox? (Answered 2026-11-19: no.)

## Proposed additions to candidate-facts.md

- 2026-11-19: Okta Workflows never used. *(Riley approved; added.)*
