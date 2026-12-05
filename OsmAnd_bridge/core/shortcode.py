#! python3  # noqa: E265

"""Decoding of OsmAnd AV notes file names (OSM-like short codes).

Pure Python: no QGIS import here, so that it can be unit tested.
"""

import math


def decode_short_code(shortcode: str) -> list:
    """
    From a shortcode string, returns a list with XY coordinates and zoom level.
    Inspired by http://www.salesianer.de/util/shortcode.js
    Thanks H. v. Hatzfeld http://www.salesianer.de/hatzfeld/

    :param shortcode: a string which represents a pair of geographical coordinates and a zoom level
    :type shortcode: str
    :return: Y coordinates (latitude), X coordinates (longitude), zoom level
    :rtype: list [float, float, int]
    """

    char_array = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_~"
    x = 0
    y = 0
    z = -8
    n = 0  # number of coordinate digits read
    for char in shortcode:
        digit = char_array.find(char)
        if digit == -1:
            break
        x <<= 3
        y <<= 3
        for j in range(2, -1, -1):
            if digit & (1 << (j + j + 1)):
                x |= 1 << j
            if digit & (1 << (j + j)):
                y |= 1 << j
        z += 3
        n += 1

    x = x * math.pow(2, 2 - 3 * n) * 90 - 180
    y = y * math.pow(2, 2 - 3 * n) * 45 - 90

    # Trailing "-" refine the zoom level: "-" means zoom - 2, "--" means zoom - 1
    if shortcode[n : n + 1] == "-":
        z -= 2
        if shortcode[n + 1 : n + 2] == "-":
            z += 1

    # Returns [latitude (y), longitude (x), zoom]
    return [y, x, z]
