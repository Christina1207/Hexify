from math import sqrt

import pytest

from png2svg.geometry import grid_centers, hexagon_vertices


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


def test_grid_centers():
    centers = grid_centers(5, 3, 2)

    expected = [
        (0, 0),
        (0, 2 * sqrt(3)),
        (3, sqrt(3)),
        (6, 0),
        (6, 2 * sqrt(3)),
    ]

    assert len(centers) == len(expected)

    for center, point in zip(centers, expected, strict=True):
        assert center == pytest.approx(point)


@pytest.mark.parametrize(
    "width, height, radius",
    [
        (0, 3, 2),
        (5, 0, 2),
        (5, 3, 0),
        (5, 3, -1),
    ],
)
def test_invalid_grid_dimensions(width, height, radius):
    with pytest.raises(ValueError):
        grid_centers(width, height, radius)
