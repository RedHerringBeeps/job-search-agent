#!/usr/bin/env python3
"""Read LinkedIn job-alert emails from Gmail and write one record per unique posting.

Read-only: uses a gmail.readonly OAuth token file (the JSON a Google Workspace MCP
server or any OAuth client caches, with client_id, client_secret, refresh_token and
token_uri). Never prints credentials, never writes back to Gmail, never touches
LinkedIn itself. Standard library only.

Usage:
  python3 -I scripts/gmail_intake.py --out data/queue/<date>/intake.jsonl \
      --creds ~/.config/job-agent/gmail-token.json \
      [--query 'label:JobAlerts newer_than:1d'] [--search-ids '<id>=A,<id>=B']

--creds defaults to $GMAIL_TOKEN_FILE. --search-ids maps LinkedIn saved-search ids
(the ssid in alert links) to the search letters in config/searches.md; it defaults
to $JOB_ALERT_SEARCH_IDS. Alerts from unmapped searches are tagged "other".
"""
import argparse
import base64
import json
import os
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://gmail.googleapis.com/gmail/v1/users/me"

JOB_URL = re.compile(r"linkedin\.com/(?:comm/)?jobs/view/(\d+)")
SSID = re.compile(r"ssid_(\d+)")
NOISE = re.compile(
    r"^(Your job alert for|Manage alerts:|See all jobs|Edit alert|<strong|New jobs from your other alerts"
    r"|\d+\+? new jobs? match|View job:|Apply with resume|This company is actively hiring|Fast growing"
    r"|Actively recruiting|\d+ (connection|school alum|company alum)|Be an early applicant|Promoted"
    r"|Easy Apply|Top applicant|Jobs you may be interested in|You may be a fit)",
    re.I,
)
SIGNALS = {
    "actively_hiring": re.compile(r"actively (hiring|recruiting)", re.I),
    "fast_growing": re.compile(r"^Fast growing", re.I),
    "connections": re.compile(r"^(\d+) connection", re.I),
    "alumni": re.compile(r"^(\d+) (school|company) alum", re.I),
}


def parse_search_ids(spec):
    """'123=A,456=B' -> {'123': 'A', '456': 'B'}"""
    pairs = (item.split("=", 1) for item in (spec or "").split(",") if "=" in item)
    return {k.strip(): v.strip() for k, v in pairs if k.strip()}


def access_token(creds):
    c = json.loads(Path(creds).expanduser().read_text(encoding="utf-8"))
    body = urllib.parse.urlencode({
        "client_id": c["client_id"],
        "client_secret": c["client_secret"],
        "refresh_token": c["refresh_token"],
        "grant_type": "refresh_token",
    }).encode()
    req = urllib.request.Request(c.get("token_uri", "https://oauth2.googleapis.com/token"), data=body)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)["access_token"]
    except urllib.error.HTTPError as e:
        try:
            err = json.load(e)
            detail = f"{err.get('error')}: {err.get('error_description', '')}"
        except ValueError:
            detail = ""
        sys.exit(f"token refresh failed: HTTP {e.code} {detail}")


def get(token, path, **params):
    url = f"{API}/{path}"
    if params:
        url += "?" + urllib.parse.urlencode(params, doseq=True)
    req = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.load(r)


def list_ids(token, query):
    ids, page = [], None
    while True:
        params = {"q": query, "maxResults": 100}
        if page:
            params["pageToken"] = page
        res = get(token, "messages", **params)
        ids += [m["id"] for m in res.get("messages", [])]
        page = res.get("nextPageToken")
        if not page:
            return ids


def find_part(payload, mime):
    if payload.get("mimeType") == mime and payload.get("body", {}).get("data"):
        return base64.urlsafe_b64decode(payload["body"]["data"]).decode("utf-8", "replace")
    for p in payload.get("parts", []) or []:
        found = find_part(p, mime)
        if found:
            return found
    return None


def parse_cards(text, searches=None):
    """Split a plain-text alert into job cards: title, company, location + signals."""
    searches = searches or {}
    cards = []
    for block in re.split(r"\n-{10,}\n", text):
        m = JOB_URL.search(block)
        if not m:
            continue
        lines = [l.strip() for l in block.splitlines() if l.strip()]
        fields = [l for l in lines if not NOISE.match(l) and not l.startswith("http")]
        if len(fields) < 2:
            continue
        ssid = SSID.search(block[m.start():])
        card = {
            "job_id": m.group(1),
            "title": fields[0],
            "company": fields[1],
            "location": fields[2] if len(fields) > 2 else "",
            "search": searches.get(ssid.group(1), "other") if ssid else "rec",
        }
        for name, rx in SIGNALS.items():
            for l in lines:
                s = rx.search(l)
                if s:
                    card[name] = int(s.group(1)) if s.groups() and s.group(1).isdigit() else True
        cards.append(card)
    return cards


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", default="label:JobAlerts newer_than:1d")
    ap.add_argument("--out", required=True)
    ap.add_argument("--creds", default=os.environ.get("GMAIL_TOKEN_FILE"))
    ap.add_argument("--search-ids", default=os.environ.get("JOB_ALERT_SEARCH_IDS", ""))
    args = ap.parse_args()
    if not args.creds:
        sys.exit("No token file: pass --creds or set GMAIL_TOKEN_FILE.")
    searches = parse_search_ids(args.search_ids)

    token = access_token(args.creds)
    ids = list_ids(token, args.query)
    jobs, per_email, unparsed = {}, [], []
    for mid in ids:
        msg = get(token, f"messages/{mid}", format="full")
        headers = {h["name"].lower(): h["value"] for h in msg["payload"].get("headers", [])}
        subject, date = headers.get("subject", ""), headers.get("date", "")
        text = find_part(msg["payload"], "text/plain")
        cards = parse_cards(text, searches) if text else []
        claimed = re.search(r"(\d+) new jobs? match", text or "")
        per_email.append((date[:16], len(cards), claimed.group(1) if claimed else "-", subject[:70]))
        if not cards:
            unparsed.append((mid, subject))
        for c in cards:
            j = jobs.setdefault(c["job_id"], {**c, "url": f"https://www.linkedin.com/jobs/view/{c['job_id']}/",
                                              "searches": [], "email_ids": [], "first_seen": date})
            if c["search"] not in j["searches"]:
                j["searches"].append(c["search"])
            if mid not in j["email_ids"]:
                j["email_ids"].append(mid)
            j.pop("search", None)

    out = Path(args.out).expanduser()
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8") as f:
        for j in jobs.values():
            f.write(json.dumps(j, ensure_ascii=False) + "\n")

    cards_total = sum(n for _, n, _, _ in per_email)
    print(f"emails: {len(ids)}  cards: {cards_total}  unique jobs: {len(jobs)}  -> {out}")
    by_src = {}
    for j in jobs.values():
        for s in j["searches"]:
            by_src[s] = by_src.get(s, 0) + 1
    print("unique jobs by search:", dict(sorted(by_src.items())))
    if unparsed:
        print("UNPARSED emails:")
        for mid, subj in unparsed:
            print(f"  {mid}  {subj[:80]}")
    print("per email (date | cards | claimed | subject):")
    for row in per_email:
        print("  " + " | ".join(str(x) for x in row))


if __name__ == "__main__":
    main()
