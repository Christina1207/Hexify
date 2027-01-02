from xml.etree import ElementTree as ET

import pytest
from PIL import Image

from png2svg.converter import convert_png_to_svg, convert_upload


def test_convert_png_to_svg(tmp_path):
    source = tmp_path / "input.png"
    output = tmp_path / "output.svg"

    image = Image.new("RGB", (4, 1), "red")
    image.paste("blue", (2, 0, 4, 1))
    image.save(source)

    convert_png_to_svg(source, output, radius=2)

    assert output.is_file()

    root = ET.parse(output).getroot()
    assert root.get("viewBox") == "0 0 4 1"

    polygons = root.findall("{http://www.w3.org/2000/svg}polygon")

    assert [p.get("fill") for p in polygons] == ["#ff0000", "#0000ff"]


def test_average_color(tmp_path):
    source = tmp_path / "input.png"
    output = tmp_path / "output.svg"

    image = Image.new("RGB", (2, 1), "red")
    image.putpixel((1, 0), (0, 0, 255))
    image.save(source)

    convert_png_to_svg(source, output)

    assert output.is_file()

    root = ET.parse(output).getroot()

    assert len(root) == 1
    assert root[0].get("fill") == "#800080"


@pytest.mark.parametrize("radius", [0, -1, float("nan"), float("inf")])
def test_invalid_radius(tmp_path, radius):
    source = tmp_path / "input.png"
    Image.new("RGB", (2, 2)).save(source)

    with pytest.raises(ValueError, match="Radius"):
        convert_png_to_svg(source, tmp_path / "output.svg", radius)


def test_same_path(tmp_path):
    source = tmp_path / "input.png"
    Image.new("RGB", (2, 2)).save(source)

    with pytest.raises(ValueError, match="output"):
        convert_png_to_svg(source, source)


def test_convert_upload(tmp_path):
    source = tmp_path / "input.png"
    Image.new("RGB", (4, 1), "red").save(source)

    svg = convert_upload(source.read_bytes(), radius=2)

    assert svg

    root = ET.fromstring(svg)

    assert root.tag == "{http://www.w3.org/2000/svg}svg"
    assert len(root) == 2
