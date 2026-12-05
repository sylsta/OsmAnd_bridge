#! python3  # noqa: E265

"""OsmAnd colour expression (no QGIS needed; evaluated in tests/qgis)."""

import unittest

from OsmAnd_bridge.core.osmand_style import osmand_color_expression


class TestColorExpression(unittest.TestCase):
    def test_expression(self):
        expression = osmand_color_expression("#e31a1c")
        self.assertIn("'#e31a1c'", expression)
        self.assertIn('"osmand_color"', expression)
        self.assertTrue(expression.startswith("CASE ") and expression.endswith(" END"))

    def test_bad_default(self):
        for value in ("red", "#12345", "#1234567g", "'); drop"):
            with self.assertRaises(ValueError):
                osmand_color_expression(value)


if __name__ == "__main__":
    unittest.main()
