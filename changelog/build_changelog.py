#!/usr/bin/env python3
"""
Build /changelog from the registry's CHANGELOG.md, and stamp its last-updated date on
the home-page card.

    uv run --with markdown python changelog/build_changelog.py <registry checkout>

The source of truth is CHANGELOG.md in WIEMIP/wiemip-data-registry: edit it there,
never here. The nightly api-docs.yml workflow runs this against registry main and
commits changelog/index.html and index.html. The date is the last commit to
CHANGELOG.md, so a local run against a checkout with unpushed edits shows text and a
date the site will not have.
"""

from __future__ import annotations

import datetime
import re
import subprocess
import sys
from pathlib import Path

try:
    import markdown
except ModuleNotFoundError:
    sys.exit(
        "This script needs python-markdown. Run it as:\n"
        "    uv run --with markdown python changelog/build_changelog.py <registry checkout>"
    )

# --- edit me ---------------------------------------------------------------
CHANGELOG_DIR = Path(__file__).resolve().parent
OUT = CHANGELOG_DIR / "index.html"
HOME_PAGE = CHANGELOG_DIR.parent / "index.html"
# The card text between these markers on the home page is rewritten on every build.
CARD_MARKERS = re.compile(r"(<!-- changelog-card -->).*?(<!-- /changelog-card -->)", re.S)

SIDEBAR_LINKS = [
    ("Source (CHANGELOG.md)", "https://github.com/WIEMIP/wiemip-data-registry/blob/main/CHANGELOG.md"),
    ("Simulation progress", "/progress-tracker/"),
    ("Docs", "/docs/"),
]
# h2 only: one sidebar link per dated entry.
EXTENSIONS = ["extra", "toc", "sane_lists"]
EXTENSION_CONFIGS = {"toc": {"permalink": "#", "toc_depth": "2-2"}}
# ---------------------------------------------------------------------------

# The docs shell (assets/styles.css, .docs-* / .doc), minus search, as in updates/.
TEMPLATE = """<!doctype html>
<!-- GENERATED from wiemip-data-registry's CHANGELOG.md by changelog/build_changelog.py — edit the registry's file, not this one. -->
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>WIEMIP · Data changelog</title>
  <meta name="description" content="Changes to wiemip_registry that move numbers, and the decisions behind them.">
  <link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="/assets/favicon-16.png">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
  <link rel="stylesheet" href="/assets/styles.css">
</head>
<body class="docs-body">
  <input type="checkbox" id="docs-nav-toggle" class="docs-nav-toggle" hidden>
  <div class="docs-shell">
    <aside class="docs-sidebar">
      <a class="docs-brand" href="/">
        <span class="docs-brand-mark">W</span>
        <span>
          <strong>WIEMIP data changelog</strong>
          <small>Last updated {updated}</small>
        </span>
      </a>
      <label class="docs-nav-close" for="docs-nav-toggle" aria-label="Close navigation">✕</label>
      <nav class="docs-nav" aria-label="Changelog">
        <ul class="docs-nav-pages">
{nav}
        </ul>
      </nav>
      <div class="docs-sidebar-links">
{sidebar_links}
      </div>
    </aside>

    <div class="docs-main">
      <div class="docs-topbar">
        <label class="docs-burger" for="docs-nav-toggle" aria-label="Open navigation">☰</label>
        <nav class="docs-crumbs" aria-label="Breadcrumb">
          <a href="/">WIEMIP</a> <span>›</span> Changelog
        </nav>
      </div>

      <article class="doc">
{body}
      </article>

      <footer class="docs-foot">
        WIEMIP · <a href="https://github.com/WIEMIP">github.com/WIEMIP</a>
      </footer>
    </div>
  </div>
  <label class="docs-scrim" for="docs-nav-toggle" aria-hidden="true"></label>
</body>
</html>
"""


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    registry = Path(sys.argv[1])
    source = registry / "CHANGELOG.md"

    last_commit = subprocess.run(
        ["git", "-C", str(registry), "log", "-1", "--format=%cs", "--", "CHANGELOG.md"],
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    day = datetime.date.fromisoformat(last_commit)
    updated = f"{day.day} {day:%b %Y}"

    md = markdown.Markdown(extensions=EXTENSIONS, extension_configs=EXTENSION_CONFIGS)
    body = md.convert(source.read_text())
    nav = "\n".join(
        f'          <li><a href="#{t["id"]}">{t["name"]}</a></li>' for t in md.toc_tokens
    )
    sidebar_links = "\n".join(
        f'        <a href="{href}">{label}</a>' for label, href in SIDEBAR_LINKS
    )
    OUT.write_text(TEMPLATE.format(
        updated=updated,
        nav=nav,
        sidebar_links=sidebar_links,
        body=body,  # flush left: indenting would shift every <pre> line
    ))

    home = HOME_PAGE.read_text()
    if not CARD_MARKERS.search(home):
        sys.exit(f"{HOME_PAGE} has no <!-- changelog-card --> markers.")
    card = f"Changelog of WIEMIP data, last updated {updated}"
    HOME_PAGE.write_text(CARD_MARKERS.sub(rf"\g<1>{card}\g<2>", home))
    print(f"{source} -> {OUT.relative_to(HOME_PAGE.parent)}: {len(md.toc_tokens)} entries, updated {updated}")
