import pytest
from PIL import Image

from png2svg.sampling import load_png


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
