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
    if width <= 0 or height <= 0 or radius <= 0:
        raise ValueError("Width, height and radius must be positive")

    dx = 1.5 * radius
    dy = sqrt(3) * radius
    centers = []
    column = 0

    while column * dx < width + radius:
        x = column * dx
        y = dy / 2 if column % 2 else 0.0

        while y < height + dy / 2:
            centers.append((x, y))
            y += dy

        column += 1

    return centers
