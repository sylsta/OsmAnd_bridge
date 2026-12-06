"""MkDocs hook: "Page generated on …" at the bottom of each page (see hooks: in mkdocs.yml).

A hook, not a Markdown extension: Python-Markdown also runs the postprocessors of
its extensions on the title of each heading for the table of contents, so the
date was added to every entry of the table of contents.
"""

from datetime import datetime, timezone


def on_page_content(html, page, config, files):
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    return f"{html}\n<hr>\n<p><small><em>Page generated on: {now}</em></small></p>\n"
