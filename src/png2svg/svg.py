from pathlib import Path
from xml.etree import ElementTree as ET

from png2svg.geometry import hexagon_vertices


def create_svg(width: int, height: int) -> ET.Element:
    """Create an empty SVG with the given dimensions."""
    return ET.Element(
        "svg",
        xmlns="http://www.w3.org/2000/svg",
        width=str(width),
        height=str(height),
        viewBox=f"0 0 {width} {height}",
    )


def add_hexagon(
    svg: ET.Element, x: float, y: float, radius: float, color: tuple[int, int, int]
) -> None:
    """Add a colored hexagon to the SVG."""
    vertices = hexagon_vertices(x, y, radius)

    points = " ".join(f"{vx},{vy}" for vx, vy in vertices)

    r, g, b = color
    fill = f"#{r:02x}{g:02x}{b:02x}"

    ET.SubElement(svg, "polygon", points=points, fill=fill, stroke=fill)


def save_svg(svg: ET.Element, path: str | Path) -> None:
    """Save the SVG to a file."""
    ET.ElementTree(svg).write(path, encoding="utf-8", xml_declaration=True)
