from xml.etree import ElementTree as ET

import pytest
from click.testing import CliRunner
from PIL import Image

from png2svg.cli import main


@pytest.fixture
def paths(tmp_path):
    source = tmp_path / "input.png"
    output = tmp_path / "output.svg"

    Image.new("RGB", (4, 1), "red").save(source)

    return source, output


@pytest.mark.parametrize("options, count", [([], 1), (["--radius", "2"], 2)])
def test_cli_conversion(paths, options, count):
    source, output = paths

    result = CliRunner().invoke(main, [str(source), str(output), *options])

    assert result.exit_code == 0, result.output
    assert output.is_file()
    assert len(ET.parse(output).getroot()) == count


def test_cli_invalid_radius(paths):
    source, output = paths

    result = CliRunner().invoke(main, [str(source), str(output), "-r", "0"])

    assert result.exit_code == 1
    assert "Radius" in result.output
    assert not output.exists()


def test_cli_overwrite(paths):
    source, output = paths
    output.write_text("original", encoding="utf-8")
    args = [str(source), str(output)]

    result = CliRunner().invoke(main, args)

    assert result.exit_code == 1
    assert "--force" in result.output
    assert output.read_text(encoding="utf-8") == "original"

    result = CliRunner().invoke(main, [*args, "--force"])

    assert result.exit_code == 0, result.output
    assert ET.parse(output).getroot().tag == "{http://www.w3.org/2000/svg}svg"


def test_cli_wrong_extension(paths):
    source, output = paths
    wrong = output.with_suffix(".txt")

    result = CliRunner().invoke(main, [str(source), str(wrong)])

    assert result.exit_code == 1
    assert ".svg" in result.output
    assert not wrong.exists()
