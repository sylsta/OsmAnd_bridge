from datetime import UTC, datetime

from markdown.extensions import Extension
from markdown.postprocessors import Postprocessor


class GeneratedDatePostprocessor(Postprocessor):
    def run(self, text):
        now = datetime.now(UTC).strftime("%Y-%m-%d %H:%M UTC")
        # postprocessors work on the HTML output: write HTML, not Markdown
        footer = f"\n<hr>\n<p><small><em>Page generated on: {now}</em></small></p>"

        return text + footer


class GeneratedDateExtension(Extension):
    def extendMarkdown(self, md):
        md.postprocessors.register(GeneratedDatePostprocessor(), "generated_date", 27)


def makeExtension(**kwargs):
    return GeneratedDateExtension(**kwargs)
