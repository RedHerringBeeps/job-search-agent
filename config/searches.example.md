<!--
Example alert searches. Copy to config/searches.md (git-ignored).
The agent never edits LinkedIn. job-memory proposes changes here as old → new → why,
and you paste the approved query into the alert yourself.
-->

# Job-alert searches

The live boolean queries behind the `JobAlerts` Gmail label. Each runs as a daily email alert.
Map each search's id (the `ssid` in alert links) to its letter with `--search-ids` or
`JOB_ALERT_SEARCH_IDS` when running `scripts/gmail_intake.py`.

Before saving a search: operators must be UPPERCASE (`OR`, `NOT`), quotes must be straight, and
long queries get silently truncated, so check the first page has no QA titles and that a known
posting for one of the later terms still shows up.

## Live

### A. Core automation
```
("workflow automation" OR "business automation" OR "process automation" OR "automation engineer" OR "automation specialist") NOT (QA OR "test automation" OR "quality assurance" OR SDET)
```

### B. AI, internal
```
("AI automation" OR "AI enablement" OR "AI transformation" OR "AI operations" OR "internal AI" OR "AI agents") AND (Zapier OR n8n OR Workato OR "no-code" OR "low-code" OR "business processes" OR "non-technical") NOT (QA OR "test automation" OR "data scientist" OR researcher)
```

### C. Tools and systems
```
(Zapier OR Workato OR n8n OR Make OR iPaaS OR "business systems" OR "IT automation") NOT (QA OR "data analyst" OR "help desk")
```

### D. Customer-facing (tagged, low priority)
```
("forward deployed engineer" OR "solutions engineer" OR "implementation engineer")
```

## Change history
- <YYYY-MM-DD>: A–D created.
- <YYYY-MM-DD>: B narrowed with an AND group of business-context terms. Why: in the dry run, most
  "Must have: none" Skips came from B (engineering jobs that only mention AI agents). You approved
  it and updated the alert yourself.
