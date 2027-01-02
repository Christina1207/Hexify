from pathlib import Path

import click

from png2svg.converter import convert_png_to_svg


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
    if output.suffix.lower() != ".svg":
        raise click.ClickException("Output must end in .svg")

    if output.exists() and not force:
        raise click.ClickException("Output already exists. Use --force to replace it.")

    try:
        convert_png_to_svg(source, output, radius)
    except (ValueError, OSError) as exc:
        raise click.ClickException(str(exc)) from exc

    click.echo(f"Saved {output}")
