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
    return (0, 0, 0)
