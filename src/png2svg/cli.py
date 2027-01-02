from pathlib import Path

import click


@click.command("png2svg")
@click.argument("source", type=click.Path(exists=True, dir_okay=False, path_type=Path))
@click.argument("output", type=click.Path(dir_okay=False, path_type=Path))
@click.option(
    "-r",
    "--radius",
    type=float,
    default=13.0,
    show_default=True,
    help="Hexagon radius in pixels.",
)
@click.option("-f", "--force", is_flag=True, help="Replace an existing SVG.")
def main(source: Path, output: Path, radius: float, force: bool) -> None:
    """Convert SOURCE into an SVG file at OUTPUT."""
    pass
