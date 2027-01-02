import pytest
from PIL import Image

from png2svg.sampling import load_png, sample_hexagon


def test_load_png(tmp_path):
    path = tmp_path / "test.png"
    Image.new("RGB", (3, 2), (10, 20, 30)).save(path)

    image = load_png(path)

    assert image.size == (3, 2)
    assert image.getpixel((1, 1)) == (10, 20, 30)


def test_load_grayscale_png(tmp_path):
    path = tmp_path / "gray.png"
    Image.new("L", (2, 2), 80).save(path)

    image = load_png(path)

    assert image.mode == "RGB"
    assert image.getpixel((0, 0)) == (80, 80, 80)


def test_reject_non_png(tmp_path):
    path = tmp_path / "fake.png"
    Image.new("RGB", (2, 2)).save(path, format="JPEG")

    with pytest.raises(ValueError):
        load_png(path)


def test_sample_hexagon():
    image = Image.new("RGB", (4, 4), (0, 0, 0))
    image.putpixel((0, 1), (120, 60, 240))
    image.putpixel((0, 0), (255, 255, 255))

    assert sample_hexagon(image, 2, 2, 2) == (10, 5, 20)


def test_sample_at_corner():
    image = Image.new("RGB", (4, 4), (0, 0, 0))
    image.putpixel((0, 0), (90, 60, 30))

    assert sample_hexagon(image, 0, 0, 2) == (30, 20, 10)


def test_sample_with_center_outside_image():
    image = Image.new("RGB", (5, 3), (10, 20, 30))

    assert sample_hexagon(image, 6, 0, 2) == (10, 20, 30)


def test_sample_without_pixels():
    image = Image.new("RGB", (5, 3))

    assert sample_hexagon(image, 10, 10, 2) is None


def test_sample_excludes_rows_outside_hexagon():
    image = Image.new("RGB", (3, 3), "blue")
    image.paste("red", (0, 1, 3, 2))

    assert sample_hexagon(image, 1.5, 1.5, 1) == (255, 0, 0)
