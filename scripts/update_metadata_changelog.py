#! python3  # noqa: E265

"""Write the changelog of metadata.txt from CHANGELOG.md, with the release dates.

It also writes the version and date of the last release into CITATION.cff.

qgis-plugin-ci can fill the changelog of metadata.txt itself, but only with
"Version X.Y.Z:" lines, without dates: it is disabled (changelog_include = false
in setup.cfg) and this script writes it instead, before a release:

    python scripts/update_metadata_changelog.py          # update metadata.txt and CITATION.cff
    python scripts/update_metadata_changelog.py --check  # fail if not up to date

The unit tests run the check: CI fails when CHANGELOG.md was changed without
updating metadata.txt, or when the version of metadata.txt is not the last one
of CHANGELOG.md.
"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHANGELOG = ROOT / "CHANGELOG.md"
METADATA = ROOT / "OsmAnd_bridge" / "metadata.txt"
CITATION = ROOT / "CITATION.cff"

# "## 2.5.0 - 2026-12-05" (as qgis-plugin-ci reads it)
_HEADING = re.compile(r"^## \[?(\d+\.\d+\.\d+)\]?\s*-\s*(\d{4}-\d{2}-\d{2})\s*$")


def read_releases(changelog_text: str) -> list:
    """Return [(version, date, [lines])] of CHANGELOG.md, most recent first."""
    releases = []
    for line in changelog_text.splitlines():
        match = _HEADING.match(line)
        if match:
            releases.append((match.group(1), match.group(2), []))
        elif line.startswith("## "):
            releases.append(None)  # a section that is not a release: its lines are ignored
        elif releases and releases[-1] is not None and line.strip() and not line.startswith("<!--"):
            releases[-1][2].append(line.rstrip())
    return [release for release in releases if release is not None]


def _plain(line: str) -> str:
    """Text for metadata.txt: no Markdown code marks, no "%".

    QGIS and plugins.qgis.org read metadata.txt with configparser: a "%" would be
    taken as an interpolation and break the reading of the changelog.
    """
    return line.replace("`", "").replace("%", "")


def changelog_block(releases: list) -> str:
    """The "changelog=" entry of metadata.txt, continuation lines indented."""
    lines = ["changelog="]
    for version, date, text in releases:
        lines.append(f"    {version} ({date})")
        lines.extend(f"        {_plain(line)}" for line in text)
    return "\n".join(lines) + "\n"


def updated_metadata(metadata_text: str, releases: list) -> str:
    """metadata.txt with its changelog entry (the last entry of the file) replaced."""
    index = metadata_text.find("\nchangelog=")
    if index == -1:
        raise ValueError("no changelog= entry in metadata.txt")
    head = metadata_text[: index + 1]
    # the entry ends at the next line that is neither indented nor empty
    rest = metadata_text[index + 1 :].splitlines(keepends=True)
    tail_start = next(
        (i for i, line in enumerate(rest[1:], 1) if line.strip() and not line[0].isspace()),
        len(rest),
    )
    tail = "".join(rest[tail_start:])
    return head + changelog_block(releases) + (("\n" + tail) if tail else "")


def updated_citation(citation_text: str, version: str, date: str) -> str:
    """CITATION.cff with its "version" and "date-released" set to the last release."""
    for key, value in (("version", version), ("date-released", f'"{date}"')):
        citation_text, count = re.subn(rf"^{key}:.*$", f"{key}: {value}", citation_text, flags=re.M)
        if count != 1:
            raise ValueError(f"CITATION.cff: expected one {key}: line, found {count}")
    return citation_text


def metadata_version(metadata_text: str) -> str:
    match = re.search(r"^version=(.*)$", metadata_text, re.M)
    return match.group(1).strip() if match else ""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="only check that metadata.txt is up to date")
    args = parser.parse_args()

    releases = read_releases(CHANGELOG.read_text(encoding="utf-8"))
    metadata = METADATA.read_text(encoding="utf-8")
    if not releases:
        print("No '## X.Y.Z - YYYY-MM-DD' section in CHANGELOG.md", file=sys.stderr)
        return 1
    if metadata_version(metadata) != releases[0][0]:
        print(
            f"version={metadata_version(metadata)} in metadata.txt, but the last release of "
            f"CHANGELOG.md is {releases[0][0]}",
            file=sys.stderr,
        )
        return 1
    expected = updated_metadata(metadata, releases)
    citation = CITATION.read_text(encoding="utf-8")
    expected_citation = updated_citation(citation, releases[0][0], releases[0][1])
    if args.check:
        stale = [
            name
            for name, current, wanted in (
                ("metadata.txt (changelog)", metadata, expected),
                ("CITATION.cff (version, date-released)", citation, expected_citation),
            )
            if current != wanted
        ]
        if stale:
            print(f"Out of date: {', '.join(stale)}; run make changelog", file=sys.stderr)
            return 1
        return 0
    if expected != metadata:
        METADATA.write_text(expected, encoding="utf-8")
        print(f"{METADATA.relative_to(ROOT)}: changelog updated ({len(releases)} releases)")
    if expected_citation != citation:
        CITATION.write_text(expected_citation, encoding="utf-8")
        print(f"{CITATION.relative_to(ROOT)}: version {releases[0][0]} of {releases[0][1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
