from math import sqrt


def hexagon_vertices(x: float, y: float, radius: float) -> list[tuple[float, float]]:
    """Return the six vertices of a flat-top hexagon."""
    half_width = radius / 2
    half_height = sqrt(3) * radius / 2

    return [
        (x + radius, y),
        (x + half_width, y + half_height),
        (x - half_width, y + half_height),
        (x - radius, y),
        (x - half_width, y - half_height),
        (x + half_width, y - half_height),
    ]


def grid_centers(width: int, height: int, radius: float) -> list[tuple[float, float]]:
    """Return the centers of a flat-top grid covering the image."""
    return []
