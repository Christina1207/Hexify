# Hexify

[![Continuous Integration](https://github.com/Christina1207/Hexify/actions/workflows/ci.yml/badge.svg)](https://github.com/Christina1207/Hexify/actions/workflows/ci.yml)

Hexify turns a PNG into an SVG wallpaper made of flat-top hexagons. Each polygon
gets the average colour of the pixels inside it. You can zoom in on the result
or open it in Inkscape and edit individual hexagons.

| Input PNG | Generated SVG |
| --- | --- |
| [![Original wallpaper](examples/input.png)](examples/input.png) | [![Hexagonal wallpaper](examples/output.svg)](examples/output.svg) |

The sample might seem like there are black/white boundaries around the hexagons but they are not really there, to verify open the actual svg file to view it.
## Quick start

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and Git.
The project uses Python 3.12 or later and pins Python 3.12 for development.

```sh
git clone https://github.com/Christina1207/Hexify.git
cd Hexify
uv sync --locked
uv run png2svg examples/input.png wallpaper.svg --radius 12.99
```

Open `wallpaper.svg` in a browser or Inkscape. The example produces 1,081
polygons. To use your own image, replace `examples/input.png` with its path.

## Command line

```sh
uv run png2svg --help
uv run png2svg examples/input.png small.svg -r 6
uv run png2svg examples/input.png large.svg -r 25
```

| Argument or option | What it does |
| --- | --- |
| `SOURCE` | Path to an existing PNG file. |
| `OUTPUT` | Path ending in `.svg`. The parent directory must exist. |
| `-r`, `--radius` | Distance in pixels from the centre of a hexagon to a vertex. The default is 13. Positive decimal values are accepted. |
| `-f`, `--force` | Replace an existing output file. Without this flag the CLI stops if the file exists. |

A smaller radius keeps more local detail and creates more polygons. A larger
radius blends more colours together. Try a radius close to 13 for the example
wallpaper. Very small radii can use a lot of memory.

## Marimo notebook

From the repository root, run

```sh
uv run marimo run notebooks/hexify.py
```

Choose a PNG, move the radius slider and download the result as
`wallpaper.svg`. The slider uses whole numbers from 3 to 40. Use the CLI for
a decimal radius such as 12.99.

To edit the notebook, run `uv run marimo edit notebooks/hexify.py`.

## Python library

After installation, run the following in a Python script from the repository root.

```python
from png2svg.converter import convert_png_to_svg

convert_png_to_svg("examples/input.png", "result.svg", radius=12.99)
```

The Python function can replace an existing output file. Use a different path
from the input. For uploaded files, `convert_upload(data, radius)` takes PNG
bytes and returns SVG bytes.

## How it works

1. Pillow reads the PNG and converts it to RGB. Transparency is discarded.
2. The grid starts at the top-left corner. For radius `r`, columns are spaced
   `1.5 × r` apart and rows are spaced `√3 × r` apart. Every second column
   moves down by half a row.
3. For each hexagon, the sampler checks pixel centres inside its bounding
   rectangle. Only pixels inside the hexagon and the image count towards
   the average. A hexagon with no sampled pixels is skipped.
4. The SVG writer uses the six vertices and the average RGB colour to draw
   a polygon. Its outline matches its fill to reduce seams between neighbours.

The grid is fixed at the origin. Hexify does not detect the grid in the source
automatically, so images with different spacing or alignment may look softer.

## Development

```sh
uv run ruff format --check .
uv run ruff check .
uv run pytest --cov=png2svg --cov-report=term-missing
uv build
```

Tests cover grid geometry, image loading, colour sampling, SVG output, file
conversion, uploads and CLI options. The notebook can be checked manually by
uploading the sample PNG, changing the radius and opening the download.

GitHub Actions runs the checks on pull requests to `main` and pushes to `main`.
It builds the package and runs the tests against the installed wheel. A version
tag matching the package version, such as `v0.1.0`, runs the checks again and
publishes the wheel and source distribution on the
[Releases page](https://github.com/Christina1207/Hexify/releases).

