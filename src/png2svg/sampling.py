from math import ceil, floor, sqrt
from pathlib import Path

from PIL import Image


def load_png(path: str | Path) -> Image.Image:
    """Load a PNG image and return it in RGB format."""
    with Image.open(path) as image:
        if image.format != "PNG":
            raise ValueError("Expected a PNG image")

        return image.convert("RGB")


def sample_hexagon(
    image: Image.Image, x: float, y: float, radius: float
) -> tuple[int, int, int] | None:
    """Return the average RGB color inside a hexagon."""
    root3 = sqrt(3)
    half_height = root3 * radius / 2

    left = max(0, floor(x - radius))
    right = min(image.width, ceil(x + radius))
    top = max(0, floor(y - half_height))
    bottom = min(image.height, ceil(y + half_height))

    red = green = blue = count = 0

    for py in range(top, bottom):
        dy = abs(py + 0.5 - y)

        if dy > half_height:
            continue

        for px in range(left, right):
            dx = abs(px + 0.5 - x)

            if dx + dy / root3 > radius:
                continue

            r, g, b = image.getpixel((px, py))

            red += r
            green += g
            blue += b
            count += 1

    if count == 0:
        return None

    return round(red / count), round(green / count), round(blue / count)
