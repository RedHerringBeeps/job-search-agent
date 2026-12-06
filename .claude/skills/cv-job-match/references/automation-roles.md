# Automation and AI roles: what the job really is

Read this before decoding a posting. Titles in this field are unreliable, and the same title can hide very different jobs. Classify each posting from its responsibilities and named tools.

## Contents
1. Archetypes
2. False friends
3. What separates strong candidates
4. Tool families: equivalence and honest phrasing
5. Interview probes by archetype

---

## 1. Archetypes

| Archetype | Signals in the posting | What they screen for |
|---|---|---|
| **A. Business / AI Automation Engineer** (internal operations) | "map processes with business departments", n8n / Workato / Zapier / Make, "time saved", KPIs, "own workflows in production" | Production automations with measured outcomes; a named iPaaS; SaaS integrations (CRM, ERP, HRIS); stakeholder work; growing LLM use inside workflows |
| **B. Business Systems / Integration Engineer** | Workato, Boomi, MuleSoft, Celigo; Salesforce and NetSuite data models; "governance", "SDLC", "environments" | Data mapping, sync logic, idempotency, rate limits, change management, documentation |
| **C. AI Agent / Applied AI Engineer** | Python or TypeScript, LLM APIs, tool calling, MCP, RAG, "evals", observability, agent frameworks | Code fluency; agent design; evaluation; safety against prompt injection; cost and latency trade-offs. Expect a live coding round. |
| **D. GTM / RevOps Engineer** | Clay, HubSpot, Salesforce, Apollo, enrichment, lead routing, attribution | Revenue-side metrics (pipeline, conversion, speed-to-lead) and CRM data hygiene |
| **E. Security / IT Automation** (SOAR, hyperautomation) | Torq, Tines, XSOAR, Okta Workflows; joiner-mover-leaver; alert triage | Triage logic, false-positive handling, least privilege, audit trails |
| **F. AI Enablement / Transformation** | "AI adoption", "use-case discovery", "champions", "governance", "training", vendor evaluation | Adoption numbers, policy and governance, change management. Can be mostly program management, so check how much hands-on building there is. |
| **G. Forward Deployed / Solutions / Implementation Engineer** | "customers", "deployments at client sites", "pre-sales", "POCs for prospects" | Customer-facing delivery, scoping, demos. External, not internal. |

Many postings are blends. Name the primary archetype and the secondary one, e.g. "A with a C flavor: wants n8n plus some Python".

## 2. False friends

These titles say "automation" or "AI", but the job is something else. Call it out in the verdict.

- **QA / test automation** ("AI test automation", "automation engineer" with Selenium, Playwright, SDET).
- **RPA developer** (UiPath, Automation Anywhere, Blue Prism). It's adjacent: bots that drive desktop and web UIs rather than APIs. The candidate's experience transfers partly, but the toolchain doesn't.
- **Data engineer / analytics engineer.** "Data workflows" with dbt, Airflow, Spark and heavy SQL.
- **ML engineer / researcher.** Training or fine-tuning models, MLOps.
- **DevOps / platform.** Here "automation" means CI/CD and infrastructure-as-code.
- **IT support / help desk** with "automation" as a minor bullet.

## 3. What separates strong candidates

Hiring managers for archetypes A, B, C and E screen for these. A CV that shows only "built N automations" sits in the junior pile even after ten years in the field.

1. **Production ownership.** Monitoring, alerting, retries, error routes, idempotency, data-quality checks, runbooks, fixing failures. "Built" without "kept it running" reads as a prototype maker.
2. **Measured outcomes, with a method.** Hours saved (how they were measured), cost avoided, errors removed, cycle time cut, adoption. Value metrics beat volume metrics (runs, tasks).
3. **Discovery and prioritization.** Mapping a process with its owners, finding the bottleneck, deciding what not to automate, an impact × effort habit.
4. **Platform judgment.** Build vs. buy, platform POCs with criteria, cost governance (pricing per task or operation), knowing when a workflow should become code.
5. **Engineering hygiene in no-code.** Naming conventions, versioning, staging vs. production, documentation, ownership, sprawl control, secrets handling, access control.
6. **Specific AI.** What the model does in the flow (classify, extract, summarize, route, draft), why an LLM beats rules there, how accuracy was checked, what happens when it's wrong (fallback, human in the loop), the model and its cost.
7. **Agent specifics** (for "agent builder" requirements). Goal, tools and permissions, approval gates, memory and state, evaluation, monitoring, cost per run, and what the agent is *not* allowed to do.
8. **Code fluency, stated honestly.** JavaScript, Python, Apps Script, SQL, webhooks, JSON. Postings increasingly expect "low-code plus enough code". Building with an AI coding assistant is legitimate and worth saying, but be ready to read and explain the code.
9. **Security and data handling.** Least-privilege OAuth scopes, PII handling, defenses against prompt injection, audit trails. It's rare among automation candidates, so it differentiates strongly when real.
10. **Adoption.** Training, rollout, support, the users who actually use the result.

## 4. Tool families: equivalence and honest phrasing

Within a family, patterns transfer and syntax doesn't. Hiring managers usually accept a transfer within the same family. Keyword filters don't, and interviewers probe what's specific to the tool.

| Family | Members (examples) | Transfers | Doesn't transfer automatically |
|---|---|---|---|
| Workflow / iPaaS | Zapier, Make, n8n, Workato, Tray.ai, Power Automate, Pipedream; enterprise: Boomi, MuleSoft, Celigo | Triggers and actions, data mapping, branching, webhooks, auth, error paths | n8n: self-hosting, Docker, code nodes, expression syntax. Workato: recipe lifecycle, connector SDK, enterprise governance. MuleSoft / Boomi: enterprise integration patterns. |
| SOAR / security automation | Torq, Tines, XSOAR, Splunk SOAR | Case and alert logic, enrichment, playbooks | Vendor-specific integrations |
| Identity / IT lifecycle | Okta Workflows, BetterCloud, OneLogin, JumpCloud | Joiner-mover-leaver logic, provisioning | Vendor-specific policy models |
| LLM APIs | OpenAI, Anthropic, Gemini, Azure OpenAI, Bedrock | Prompting, structured output, function and tool calling | Provider quirks, which are rarely screened for |
| Agent builders | Zapier Agents, n8n AI Agent node, Workato and Make agent features, Torq AI agents, Copilot Studio, Agentforce; code: LangGraph, OpenAI Agents SDK, Claude Agent SDK, Google ADK; MCP | The agent loop, tool design, guardrails, evaluation | Moving from visual builders to code frameworks is a real jump; state it honestly |
| CRM / ERP / HRIS | Salesforce, HubSpot, NetSuite, HiBob, BambooHR, Workday | Integrating through API and iPaaS connectors | Data models (Salesforce objects, NetSuite records), admin certifications |
| Google ecosystem | Apps Script, Gemini API, Firebase, Workspace APIs; GCP proper: Cloud Run / Functions, Pub/Sub, BigQuery, Vertex AI, Secret Manager | Apps Script projects sit on Google Cloud projects | Don't call Apps Script work "Google Cloud platform engineering". Say "Google Apps Script and Gemini API". |

**Honest phrasings:**
- Evaluated: "Ran POCs of <tools> against <current platform>; kept <choice> on cost and fit." This puts the keyword in front of the ATS truthfully *and* shows platform judgment, which many postings ask for in their responsibilities.
- Skills section: keep a separate line, `Evaluated (POC): <tools>`. Never mix evaluated tools into the hands-on list.
- Adjacent in a summary: "iPaaS automation (<hands-on platforms>; <evaluated platforms> evaluated)". Don't write "<tool>-equivalent".

## 5. Interview probes by archetype

Use these to fill the "Interview risks" section.

- **A / B:** Walk through one automation end to end. What broke in production and how did you find out? How did you measure the hours saved? How did you choose what to automate first? How do you stop no-code sprawl? Why your platform over the one the posting names?
- **C:** Design an agent for X. How do you evaluate it? How do you defend against prompt injection through tool output? When would you *not* use an agent? Live coding: parse an API response, call an LLM with structured output.
- **D:** Which revenue metric did your automation move? Explain lead routing logic.
- **E:** How do you handle false positives? How do you scope service-account permissions?
- **F:** How many people actually adopted it? How did you handle a team that refused?
- **Every archetype:** every number on the CV, and every tool listed as evaluated.
