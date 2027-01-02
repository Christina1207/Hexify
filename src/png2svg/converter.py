from math import isfinite
from pathlib import Path
from tempfile import TemporaryDirectory

from png2svg.geometry import grid_centers
from png2svg.sampling import load_png, sample_hexagon
from png2svg.svg import add_hexagon, create_svg, save_svg


def convert_png_to_svg(
    source: str | Path, output: str | Path, radius: float = 13
) -> None:
    """Convert a PNG into a mosaic of colored SVG hexagons."""
    if not isfinite(radius) or radius <= 0:
        raise ValueError("Radius must be positive and finite")

    if Path(source).resolve() == Path(output).resolve():
        raise ValueError("Choose a different output path")

    with load_png(source) as image:
        width, height = image.size

        svg = create_svg(width, height)
        svg.set("stroke-width", str(min(1, radius / 10)))

        for x, y in grid_centers(width, height, radius):
            color = sample_hexagon(image, x, y, radius)

            if color is not None:
                add_hexagon(svg, x, y, radius, color)

    save_svg(svg, output)


def convert_upload(data: bytes, radius: float) -> bytes:
    """Convert an uploaded PNG and return the SVG bytes."""
    with TemporaryDirectory() as folder:
        source = Path(folder) / "input.png"
        output = Path(folder) / "output.svg"

        source.write_bytes(data)
        convert_png_to_svg(source, output, radius)

        return output.read_bytes()
