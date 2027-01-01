from math import sqrt

import pytest

from png2svg.geometry import hexagon_vertices


def test_hexagon_vertices():
    vertices = hexagon_vertices(10, 10, 2)

    expected = [
        (12, 10),
        (11, 10 + sqrt(3)),
        (9, 10 + sqrt(3)),
        (8, 10),
        (9, 10 - sqrt(3)),
        (11, 10 - sqrt(3)),
    ]

    assert len(vertices) == 6

    for vertex, point in zip(vertices, expected, strict=True):
        assert vertex == pytest.approx(point)
