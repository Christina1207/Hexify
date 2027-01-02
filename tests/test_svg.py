from xml.etree import ElementTree as ET

from png2svg.geometry import hexagon_vertices
from png2svg.svg import add_hexagon, create_svg, save_svg


def test_svg_size():
    svg = create_svg(900, 506)

    assert svg.get("width") == "900"
    assert svg.get("height") == "506"
    assert svg.get("viewBox") == "0 0 900 506"


def test_add_hexagon():
    svg = create_svg(100, 100)
    add_hexagon(svg, 50, 40, 10, (255, 128, 5))

    assert len(svg) == 1
    polygon = svg[0]
    assert polygon.get("fill") == "#ff8005"
    assert polygon.get("stroke") == polygon.get("fill")

    points = polygon.attrib["points"].split()
    vertices = [tuple(map(float, point.split(","))) for point in points]

    assert vertices == hexagon_vertices(50, 40, 10)


def test_save_svg(tmp_path):
    path = tmp_path / "test.svg"
    svg = create_svg(100, 100)

    add_hexagon(svg, 25, 50, 20, (255, 0, 0))
    add_hexagon(svg, 75, 50, 20, (0, 0, 255))

    save_svg(svg, path)

    assert path.is_file()

    root = ET.parse(path).getroot()
    ns = "{http://www.w3.org/2000/svg}"

    assert root.tag == ns + "svg"

    polygons = root.findall(ns + "polygon")

    assert [p.get("fill") for p in polygons] == ["#ff0000", "#0000ff"]
