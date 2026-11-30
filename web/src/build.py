#! /usr/bin/env python3

"""Generate the static pages of rednotebook.app.

Usage: build.py CHANGELOG.md

Each page in this directory is inserted into template.html and written to the
parent directory. Pages may use the placeholders {{ version }} (newest
released version), {{ date }} (its release date) and {{ news }} (HTML for the
latest releases). The help page uses {{ help_version }}, {{ help_toc }},
{{ help_body }} and {{ mathjax }}, which are generated from the txt2tags
source of the built-in help.
"""

import datetime
import html
import re
import sys
from pathlib import Path


SRC = Path(__file__).resolve().parent
DEST = SRC.parent
REPO = DEST.parent
REPO_URL = "https://github.com/jendrikseipp/rednotebook"
CHANGELOG_URL = f"{REPO_URL}/blob/master/CHANGELOG.md"

MAX_RELEASES = 10
VISIBLE_RELEASES = 3

DESCRIPTION = "Open source diary and journal software for Linux, Windows and Mac"

# Pages shown in the main navigation: (filename, label).
NAV = [
    ("index.html", "About"),
    ("downloads.html", "Download"),
    ("help.html", "Help"),
    ("participate.html", "Participate"),
]

# All generated pages: (filename, title).
PAGES = [
    ("index.html", "RedNotebook"),
    ("downloads.html", "Downloads | RedNotebook"),
    ("help.html", "Help | RedNotebook"),
    ("participate.html", "Participate | RedNotebook"),
    ("screenshots.html", "Testimonials | RedNotebook"),
    ("thanks.html", "Thanks | RedNotebook"),
]

RELEASE_HEADER = re.compile(r"^# ([0-9.]+) \(((?:[0-9]{4}|[0-9]{2})-[0-9]{2}-[0-9]{2})\)$")
PLACEHOLDER = re.compile(r"\{\{ *(\w+) *\}\}")


def parse_releases(changelog, max_releases):
    """Return the newest releases as dicts with keys version, date and items."""
    releases = []
    skipping = False
    for line in changelog.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if line.startswith("# "):
            # Skip unreleased changes ("# next" or "# 2.44 (unreleased)").
            skipping = line.startswith("# next") or stripped.endswith("(unreleased)")
            if skipping:
                continue
            if len(releases) == max_releases:
                break
            match = RELEASE_HEADER.match(line)
            if not match:
                sys.exit(f"Malformed release header in changelog: {line!r}")
            version, date = match.groups()
            releases.append({"version": version, "date": date, "items": []})
        elif skipping or not stripped or not releases:
            continue
        elif stripped.startswith("* ") or not releases[-1]["items"]:
            releases[-1]["items"].append(stripped.removeprefix("* "))
        else:
            # Continuation of a multi-line item.
            releases[-1]["items"][-1] += " " + stripped
    if not releases:
        sys.exit("No releases found in changelog")
    return releases


def format_date(date):
    try:
        day = datetime.date.fromisoformat(date)
    except ValueError:
        return date
    return f"{day:%B} {day.day}, {day.year}"


def format_item(text):
    text = html.escape(text, quote=False)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    # Link issue numbers and GitHub user names.
    text = re.sub(r"(?<![\w&])#(\d+)\b", rf'<a href="{REPO_URL}/issues/\1">#\1</a>', text)
    text = re.sub(
        r"(?<![\w.])@([A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?)",
        r'<a href="https://github.com/\1">@\1</a>',
        text,
    )
    return text


def render_release(release):
    items = "\n".join(f"    <li>{format_item(item)}</li>" for item in release["items"])
    date = release["date"]
    time = f'<time datetime="{date}">{format_date(date)}</time>'
    return f"""\
<div class="release">
  <h3>Version {release["version"]} {time}</h3>
  <ul>
{items}
  </ul>
</div>"""


def render_news(releases):
    parts = [render_release(r) for r in releases[:VISIBLE_RELEASES]]
    older = releases[VISIBLE_RELEASES:]
    if older:
        parts.append("<details>\n<summary>Older releases</summary>")
        parts.extend(render_release(r) for r in older)
        parts.append("</details>")
    link = f'<a href="{CHANGELOG_URL}">changelog</a>'
    parts.append(f"<p>For the full list of changes, see the {link}.</p>")
    return "\n".join(parts)


def render_help():
    """Convert the built-in txt2tags help to HTML for the help page."""
    sys.path.insert(0, str(REPO))
    # The help shows the command line usage, which argparse derives from argv.
    sys.argv[0] = "rednotebook"
    from rednotebook.help import help_text
    from rednotebook.info import version
    from rednotebook.util import markup

    # Without headers, txt2tags returns only the table of contents and the
    # body, so we have to add the MathJax script for formulas ourselves.
    converted = markup.convert(help_text, "html", SRC, options={"toc": 1, "headers": 0})
    has_formulas = any(delimiter in help_text for delimiter in markup.MATHJAX_DELIMITERS)
    match = re.fullmatch(
        r'\s*<nav>\s*<div class="body">(.*?)</div>\s*</nav>\s*<div class="body">(.*)</div>\s*',
        converted,
        flags=re.S,
    )
    if not match:
        sys.exit("Unexpected HTML structure for help text")
    toc, body = (part.strip() for part in match.groups())
    # The help links to its own markup source.
    (DEST / "source.txt").write_text(help_text, encoding="utf-8")
    # Drop the empty document title that txt2tags adds.
    body = body.replace("<section~A~>\n<h1></h1>", "<section>")
    body = body.replace('<span style="color:red">', '<span class="hashtag">')
    body = re.sub(r"\s+</pre>", "\n</pre>", body)
    return {
        "help_version": version,
        "help_toc": toc,
        "help_body": body,
        "mathjax": markup.MATHJAX if has_formulas else "",
    }


def render_nav(current):
    links = []
    for href, label in NAV:
        attr = ' aria-current="page"' if href == current else ""
        links.append(f'<a href="{href}"{attr}>{label}</a>')
    return "\n        ".join(links)


def fill(text, values):
    def replace(match):
        key = match.group(1)
        if key not in values:
            sys.exit(f"Unknown placeholder: {match.group(0)}")
        return values[key]

    return PLACEHOLDER.sub(replace, text)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    releases = parse_releases(Path(sys.argv[1]), MAX_RELEASES)
    latest = releases[0]
    print("Newest release in changelog:", latest["version"])
    template = (SRC / "template.html").read_text(encoding="utf-8")
    shared = {
        "version": latest["version"],
        "date": format_date(latest["date"]),
        "news": render_news(releases),
        **render_help(),
    }
    for filename, title in PAGES:
        content = fill((SRC / filename).read_text(encoding="utf-8"), shared)
        page = fill(
            template,
            {
                "title": html.escape(title),
                "description": html.escape(DESCRIPTION),
                "nav": render_nav(filename),
                "content": content,
            },
        )
        (DEST / filename).write_text(page, encoding="utf-8")
        print("Wrote", DEST / filename)


if __name__ == "__main__":
    main()
