from pathlib import Path
from xml.etree import ElementTree as ET


def create_svg(width: int, height: int) -> ET.Element:
    return ET.Element("svg")


def add_hexagon(
    svg: ET.Element, x: float, y: float, radius: float, color: tuple[int, int, int]
) -> None:
    pass


def save_svg(svg: ET.Element, path: str | Path) -> None:
    pass
