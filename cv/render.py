"""Render a CV Markdown file (master-cv.md format) to HTML and PDF.

    python3 cv/render.py cv/tailored/<folder>/cv.md "Firstname-Lastname-CV"

Writes <name>.html and <name>.pdf next to the Markdown, styled by template.css.
Then checks the length: a CV over MAX_PAGES (two) exits with code 2 and says how far over it is,
so a tailored CV can't come out longer than the master. It also reports how full the last page is.
Set CV_MAX_PAGES to change the limit.
Handles only the subset master-cv.md uses: #/##/### headings, a bold headline,
a contact line, an italic role subtitle, "- " bullets, **bold** and *italic*,
and a key-numbers line: "> **140+** live workflows · **7** departments · …"
(rendered as stat tiles), and Markdown links [label](https://...) that show only the label.
"""
import html
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAX_PAGES = int(os.environ.get("CV_MAX_PAGES", "2"))
MD_LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")


def find_chrome():
    """Chrome or Edge on macOS, Windows or Linux; override with the CV_CHROME env var."""
    candidates = [
        os.environ.get("CV_CHROME"),
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        shutil.which("google-chrome"),
        shutil.which("chromium"),
    ]
    for c in candidates:
        if c and os.path.exists(c):
            return c
    sys.exit("No Chrome or Edge found; set CV_CHROME to the browser's path.")


def link(match):
    return f'<a href="{match.group(2)}">{match.group(1)}</a>'


def inline(text):
    text = html.escape(text, quote=False)
    text = MD_LINK.sub(link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)", r"<em>\1</em>", text)
    # Keep each "·" separator on the line of the item before it, so no line starts with one.
    return text.replace(" · ", " · ")


def contact(text):
    parts = []
    for part in (p.strip() for p in text.split("·")):
        if "@" in part:
            parts.append(f'<a href="mailto:{part}">{html.escape(part)}</a>')
        elif part.startswith("linkedin.com/"):
            parts.append(f'<a href="https://www.{part}">{html.escape(part)}</a>')
        elif MD_LINK.fullmatch(part):
            parts.append(MD_LINK.sub(link, html.escape(part, quote=False)))
        else:
            parts.append(html.escape(part))
    return " · ".join(parts)


def to_html(md):
    md = re.sub(r"<!--.*?-->", "", md, flags=re.S)
    lines = [l.rstrip() for l in md.splitlines()]
    out, in_list, in_role, in_section, seen_h1 = [], False, False, False, False

    def close_list():
        nonlocal in_list
        if in_list:
            out.append("</ul>")
            in_list = False

    def close_role():
        nonlocal in_role
        close_list()
        if in_role:
            out.append("</article>")
            in_role = False

    for line in lines:
        if not line:
            continue
        if line.startswith("# "):
            out.append(f"<header><h1>{inline(line[2:])}</h1>")
            seen_h1 = True
        elif seen_h1 and line.startswith("**") and line.endswith("**"):
            out.append(f'<p class="headline">{inline(line[2:-2])}</p>')
        elif seen_h1 and "@" in line and "·" in line:
            out.append(f'<p class="contact">{contact(line)}</p></header>')
            seen_h1 = False
        elif line.startswith("## "):
            close_role()
            if in_section:
                out.append("</section>")
            out.append(f"<section><h2>{inline(line[3:])}</h2>")
            in_section = True
        elif line.startswith("### "):
            close_role()
            title, _, meta = line[4:].partition(" · ")
            meta_html = f'<span class="meta">{inline(meta)}</span>' if meta else ""
            out.append(f'<article class="role"><div class="role-head"><h3>{inline(title)}</h3>{meta_html}</div>')
            in_role = True
        elif line.startswith("> "):
            close_list()
            tiles = "".join(f'<p class="stat">{inline(item.strip())}</p>' for item in line[2:].split("·"))
            out.append(f'<div class="stats">{tiles}</div>')
        elif line.startswith("- "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline(line[2:])}</li>")
        elif line.startswith("*") and line.endswith("*") and not line.startswith("**"):
            out.append(f'<p class="role-sub">{inline(line[1:-1])}</p>')
        else:
            close_list()
            out.append(f"<p>{inline(line)}</p>")
    close_role()
    if in_section:
        out.append("</section>")
    return "\n".join(out)


def page_report(pdf):
    """Return (pages, how full the last page is in percent, or None without pypdf)."""
    try:
        from pypdf import PdfReader
    except ImportError:
        data = Path(pdf).read_bytes()
        return len(re.findall(rb"/Type\s*/Page(?![s\w])", data)), None
    reader = PdfReader(str(pdf))
    last = reader.pages[-1]
    ys = []

    def visit(text, cm, tm, *_):
        if text.strip():
            ys.append(tm[4] * cm[1] + tm[5] * cm[3] + cm[5])

    last.extract_text(visitor_text=visit)
    height = float(last.mediabox.height)
    fill = round(100 * (height - min(ys)) / height) if ys else 0
    return len(reader.pages), fill


def main():
    src = Path(sys.argv[1]).resolve()
    name = sys.argv[2] if len(sys.argv) > 2 else "cv"
    md = src.read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", md, re.M).group(1)
    css = (HERE / "template.css").read_text(encoding="utf-8")
    page = (
        "<!doctype html><html lang=\"en\"><head><meta charset=\"utf-8\">"
        f"<title>{html.escape(title)} — CV</title><style>{css}</style></head>"
        f"<body>{to_html(md)}</body></html>"
    )
    out_html = src.with_name(f"{name}.html")
    out_pdf = src.with_name(f"{name}.pdf")
    out_html.write_text(page, encoding="utf-8")
    subprocess.run(
        # The virtual time budget lets the web fonts (template.css @import) load before printing.
        [find_chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
         "--virtual-time-budget=10000", f"--print-to-pdf={out_pdf}", out_html.as_uri()],
        check=True, capture_output=True,
    )
    print(out_pdf)
    pages, fill = page_report(out_pdf)
    fill_note = f", last page about {fill}% full" if fill is not None else ""
    if pages > MAX_PAGES:
        print(f"TOO LONG: {pages} pages (limit {MAX_PAGES}){fill_note}. Cut lines that matter "
              "least for this role (cv-craft section 2, 'Two-page limit') and render again.",
              file=sys.stderr)
        sys.exit(2)
    print(f"{pages} page(s), within the {MAX_PAGES}-page limit{fill_note}.")


if __name__ == "__main__":
    main()
