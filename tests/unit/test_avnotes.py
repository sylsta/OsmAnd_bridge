#! python3  # noqa: E265

"""Location of OsmAnd AV notes read from their file name (no QGIS needed).

Cases follow OsmAnd's MediaFileNameFormat (OsmAnd-shared).
"""

import unittest
from datetime import datetime
from pathlib import Path

from OsmAnd_bridge.core.avnotes import media_type_from_file_name, parse_avnote_file_name

DIR_AVNOTES = Path(__file__).parents[1] / "fixtures" / "osmand_files" / "avnotes"

MONTPELLIER = (3.87337, 43.61592)  # xVygQgkE--
DATE = datetime(2026, 12, 5, 16, 55, 0)


class TestMediaType(unittest.TestCase):
    def test_types(self):
        self.assertEqual(media_type_from_file_name("a.jpg"), "picture")
        self.assertEqual(media_type_from_file_name("a.HEIC"), "picture")
        self.assertEqual(media_type_from_file_name("a.tif"), "picture")
        self.assertEqual(media_type_from_file_name("a.mp4"), "video")
        self.assertEqual(media_type_from_file_name("a.mov"), "video")
        self.assertEqual(media_type_from_file_name("a.3gp"), "audio")
        self.assertEqual(media_type_from_file_name("a.m4a"), "audio")
        self.assertIsNone(media_type_from_file_name("a.txt"))
        self.assertIsNone(media_type_from_file_name("jpg"))


class TestParseAvNoteFileName(unittest.TestCase):
    def assertLocation(self, note, expected=MONTPELLIER):
        self.assertIsNotNone(note)
        lon, lat = note.location
        self.assertAlmostEqual(lon, expected[0], places=4)
        self.assertAlmostEqual(lat, expected[1], places=4)

    def test_legacy(self):
        for name in ("xVygQgkE--.1.jpg", "xVygQgkE--.12.jpg", "xVygQgkE---2.jpg"):
            note = parse_avnote_file_name(name)
            self.assertLocation(note)
            self.assertEqual(note.short_link, "xVygQgkE--")
            self.assertEqual(note.description, "")
            self.assertIsNone(note.date)

    def test_legacy_with_description(self):
        note = parse_avnote_file_name("Mon rond-point xVygQgkE--.1.jpg")
        self.assertLocation(note)
        self.assertEqual(note.description, "Mon rond-point")
        note = parse_avnote_file_name("Note_xVygQgkE--.1.mp4")
        self.assertLocation(note)
        self.assertEqual(note.description, "Note")
        self.assertEqual(note.media_type, "video")

    def test_current(self):
        note = parse_avnote_file_name("Photo_2026-12-05_16-55-00_xVygQgkE--.jpg")
        self.assertLocation(note)
        self.assertEqual(note.media_type, "picture")
        self.assertEqual(note.date, DATE)
        self.assertEqual(note.description, "")

    def test_current_with_counter_and_description(self):
        note = parse_avnote_file_name("Mon rond-point Video_2026-12-05_16-55-00_xVygQgkE--_2.MP4")
        self.assertLocation(note)
        self.assertEqual(note.media_type, "video")
        self.assertEqual(note.date, DATE)
        self.assertEqual(note.description, "Mon rond-point")

    def test_current_without_location(self):
        for name in ("Audio_2026-12-05_16-55-00.3gp", "Audio_2026-12-05_16-55-00_3.m4a"):
            note = parse_avnote_file_name(name)
            self.assertIsNotNone(note, name)
            self.assertIsNone(note.short_link)
            self.assertIsNone(note.location)
            self.assertEqual(note.date, DATE)

    def test_short_link_with_underscore(self):
        """'_' belongs to the short link alphabet: it must not be taken for a counter separator."""
        note = parse_avnote_file_name("Photo_2026-12-05_16-55-00_ab_defgh--.jpg")
        self.assertEqual(note.short_link, "ab_defgh--")

    def test_not_avnotes(self):
        for name in (
            "random.jpg",  # no short link, no date
            "xVygQgkE--.jpg",  # legacy name needs a counter
            "x-xVygQgkE--.1.jpg",  # description must end with a space or "_"
            "Photo_2026-13-45_16-55-00_xVygQgkE--.jpg",  # invalid date, no legacy counter
            "Audio_2026-12-05_16-55-00_xVygQgkE--.jpg",  # type name does not match the extension
            "notes.txt",
        ):
            note = parse_avnote_file_name(name)
            self.assertTrue(note is None or note.location is None, name)

    def test_fixtures(self):
        """Every AV note of the test data set: location found, except the one recorded without."""
        results = {f.name: parse_avnote_file_name(f.name) for f in DIR_AVNOTES.iterdir()}
        located = sorted(name for name, note in results.items() if note and note.location)
        self.assertEqual(
            located,
            [
                "0Az57P2d--.1.3gp",
                "Audio_2026-11-28_12-10-00_0Az57P2d--.3gp",
                "Mon rond-point Photo_2026-11-28_12-12-00_xVygQgkE--_2.jpg",
                "xVygQgkE--.1.jpg",
                "xVygQgkE--.1.mp4",
            ],
        )
        self.assertIsNone(results["Audio_2026-11-28_12-15-00.3gp"].location)


if __name__ == "__main__":
    unittest.main()
