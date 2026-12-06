"""Check the repo before it is committed or pushed.

Usage:
    python -I -X utf8 scripts/validate.py

Checks
  1. Privacy: no private term (see below), personal email address, phone number,
     currency or salary figure, spreadsheet-style id or long numeric id in any file
     that git would commit. PDFs are scanned too when pypdf is installed.
  2. Structure: required files exist, example JSONL parses and follows the
     decision-log rules (every Skip names the rule that fired), the example
     spreadsheet id is a placeholder, EDITABLE markers in CVs are balanced, and
     relative Markdown links point at files that exist.
Exits 1 and lists every problem when anything fails.

Private terms are kept out of this public file entirely. They come from the
BANNED_TERMS environment variable (a CI secret) and from the git-ignored file
banned-terms.local.txt on the maintainer's machine. Both accept commas or new
lines; lines starting with "#" are comments. A hit is reported with the term
masked, so logs never reveal the list.
"""
import json
import os
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LOCAL_TERMS = ROOT / 'banned-terms.local.txt'


def _terms(raw):
    lines = [ln for ln in raw.splitlines() if not ln.strip().startswith('#')]
    return {t.strip().lower() for ln in lines for t in ln.split(',') if t.strip()}


TERMS = sorted(_terms(os.environ.get('BANNED_TERMS', ''))
               | (_terms(LOCAL_TERMS.read_text(encoding='utf-8')) if LOCAL_TERMS.exists() else set()))
TERM_RES = [re.compile(r'(?<![a-z0-9])' + re.escape(t) + r'(?![a-z0-9])', re.I) for t in TERMS]

FICTIONAL_EMAIL = re.compile(r'@(?:[\w-]+\.)*example\.(?:com|org|net)$|@users\.noreply\.github\.com$', re.I)
EMAIL = re.compile(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)*\.[a-z]{2,}', re.I)
PATTERNS = [
    ('phone number', re.compile(r'(?<![\w+])(?:\+972[- ]?|0)5\d[- ]?\d{3}[- ]?\d{4}(?!\d)')),
    ('phone number', re.compile(r'\+(?!1[ -]555[ -])\d{1,3}(?:[ .-]?\(?\d{2,4}\)?){2,4}(?!\d)')),
    ('currency figure', re.compile(r'₪|\bNIS\b|\bshekels?\b', re.I)),
    ('salary figure', re.compile(r'\b(?:salary|compensation|expected pay|gross pay)\b[^\n]{0,40}\d', re.I)),
    ('spreadsheet-style id', re.compile(r'(?<![\w-])(?=[\w-]*\d)(?=[\w-]*[a-z])(?=[\w-]*[A-Z])[\w-]{30,}(?![\w-])')),
    ('long numeric id', re.compile(r'(?<![\d.])\d{7,}(?![\d.])')),
]
TEXT_SUFFIXES = {'.md', '.py', '.css', '.yaml', '.yml', '.json', '.jsonl', '.txt', '.html', '.toml', ''}
REQUIRED = [
    'README.md', 'AGENTS.md', 'CLAUDE.md', 'LICENSE', 'docs/stages.md',
    '.claude/skills/cv-job-match/SKILL.md',
    '.claude/skills/cv-job-match/references/cv-craft.md',
    '.claude/skills/cv-job-match/references/automation-roles.md',
    '.claude/skills/cv-job-match/references/candidate-facts.example.md',
    'config/fit-rules.example.md', 'config/searches.example.md',
    'config/sheet.example.yaml', 'config/watchlist.example.yaml',
    'cv/render.py', 'cv/template.css', 'scripts/gmail_intake.py',
    'scripts/check_push.py', 'scripts/hooks/pre-push',
]
BUCKETS = {'Strong', 'Maybe', 'Skip'}
DECISION_KEYS = {'date', 'company', 'title', 'url', 'bucket', 'reason', 'rule', 'source'}
INTAKE_KEYS = {'job_id', 'title', 'company', 'url', 'searches'}
MD_LINK = re.compile(r'\]\((?!https?:|mailto:|#)([^)\s#]+)')
MARKER = re.compile(r'<!--\s*EDITABLE:(START|END)\s+([\w-]+)\s*-->')
errors = []


def err(where, msg):
    errors.append(f'{where}: {msg}')


def banned_hits(text):
    """Return the text with every private term masked, or None when there is no hit."""
    masked = text
    for rx in TERM_RES:
        masked = rx.sub(lambda m: '#' * len(m.group(0)), masked)
    return masked if masked != text else None


def repo_files():
    """Files git would commit: tracked plus untracked-but-not-ignored."""
    try:
        out = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
                             cwd=ROOT, capture_output=True, check=True).stdout
        files = [ROOT / f for f in out.decode('utf-8').split('\0') if f]
    except (OSError, subprocess.CalledProcessError):
        files = [p for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.parts]
    return sorted(p for p in files if p.exists())


def pdf_text(path):
    try:
        from pypdf import PdfReader
    except ImportError:
        return None
    return '\n'.join(page.extract_text() or '' for page in PdfReader(str(path)).pages)


def scan_text(text, where, patterns=True):
    for n, line in enumerate(text.splitlines(), 1):
        at = f'{where}:{n}'
        masked = banned_hits(line)
        if masked is not None:
            err(at, f'private term (masked) in {masked.strip()[:90]!r}')
            line = masked  # never echo the term through the other checks
        if not patterns:  # validate.py defines the patterns; scan it for private terms only
            continue
        for m in EMAIL.finditer(line):
            if not FICTIONAL_EMAIL.search(m.group(0)):
                err(at, f'email address {m.group(0)!r} (only example.com addresses are allowed)')
        for name, pat in PATTERNS:
            m = pat.search(line)
            if m:
                err(at, f'{name} {m.group(0)!r}')


def check_jsonl(path, rel):
    for n, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
        if not line.strip():
            continue
        try:
            rec = json.loads(line)
        except ValueError as e:
            err(f'{rel}:{n}', f'invalid JSON ({e})')
            continue
        if path.name.startswith('decisions'):
            missing = DECISION_KEYS - rec.keys()
            if missing:
                err(f'{rel}:{n}', f'decision missing {sorted(missing)}')
            if rec.get('bucket') not in BUCKETS:
                err(f'{rel}:{n}', f"bucket must be one of {sorted(BUCKETS)}, not {rec.get('bucket')!r}")
            if rec.get('bucket') == 'Skip' and not rec.get('rule'):
                err(f'{rel}:{n}', 'a Skip must name the rule that fired (guardrail 5)')
            if not str(rec.get('reason', '')).strip():
                err(f'{rel}:{n}', 'empty reason')
            if rec.get('source') not in ('agent', 'user'):
                err(f'{rel}:{n}', "source must be 'agent' or 'user'")
        elif path.name.startswith('intake'):
            missing = INTAKE_KEYS - rec.keys()
            if missing:
                err(f'{rel}:{n}', f'intake record missing {sorted(missing)}')


def check_markers(text, rel):
    open_name = None
    for n, line in enumerate(text.splitlines(), 1):
        for kind, name in MARKER.findall(line):
            if kind == 'START':
                if open_name:
                    err(f'{rel}:{n}', f'EDITABLE:START {name} inside open section {open_name}')
                open_name = name
            elif name != open_name:
                err(f'{rel}:{n}', f'EDITABLE:END {name} does not close {open_name}')
            else:
                open_name = None
    if open_name:
        err(rel, f'EDITABLE section {open_name} is never closed')


def check_links(text, path, rel):
    for n, line in enumerate(text.splitlines(), 1):
        for target in MD_LINK.findall(line):
            if not (path.parent / target).resolve().exists():
                err(f'{rel}:{n}', f'broken relative link {target!r}')


def main():
    for rel in REQUIRED:
        if not (ROOT / rel).exists():
            err(rel, 'required file is missing')
    files = repo_files()
    rels = {p.relative_to(ROOT).as_posix() for p in files}
    if LOCAL_TERMS.name in rels:
        err(LOCAL_TERMS.name, 'the private term list would be committed; it must stay git-ignored')
    skipped_pdfs = 0
    for p in files:
        rel = p.relative_to(ROOT).as_posix()
        if p.name == LOCAL_TERMS.name:
            continue
        if p.suffix.lower() == '.pdf':
            text = pdf_text(p)
            if text is None:
                skipped_pdfs += 1
            else:
                scan_text(text, rel)
            continue
        if p.suffix.lower() not in TEXT_SUFFIXES:
            continue
        text = p.read_text(encoding='utf-8', errors='replace')
        scan_text(text, rel, patterns=rel != 'scripts/validate.py')
        if p.suffix == '.jsonl':
            check_jsonl(p, rel)
        if p.suffix == '.md':
            check_links(text, p, rel)
            if 'EDITABLE:' in text:
                check_markers(text, rel)
    sheet = ROOT / 'config' / 'sheet.example.yaml'
    if sheet.exists() and not re.search(r'^spreadsheet_id:\s*"?YOUR_', sheet.read_text(encoding='utf-8'), re.M):
        err('config/sheet.example.yaml', 'spreadsheet_id must stay a YOUR_... placeholder')
    if errors:
        print(f'validate: {len(errors)} problem(s)')
        print('\n'.join('  ' + e for e in errors))
        sys.exit(1)
    note = f', {skipped_pdfs} PDF(s) not scanned (pip install pypdf)' if skipped_pdfs else ''
    if not TERMS:
        note += '; warning: no private terms loaded'
    print(f'validate: OK ({len(files)} files, privacy scan clean, {len(TERMS)} private terms{note})')


if __name__ == '__main__':
    main()
