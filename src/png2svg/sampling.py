from pathlib import Path

from PIL import Image


def load_png(path: str | Path) -> Image.Image:
    """Load a PNG image and return it in RGB format."""
    with Image.open(path) as image:
        if image.format != "PNG":
            raise ValueError("Expected a PNG image")

        return image.convert("RGB")
