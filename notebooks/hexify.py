import marimo

__generated_with = "0.26.1"
app = marimo.App()


@app.cell
def _():
    from base64 import b64encode

    import marimo as mo

    from png2svg.converter import convert_upload

    return b64encode, convert_upload, mo


@app.cell
def _(mo):
    upload = mo.ui.file(filetypes=[".png"], label="Choose a PNG")

    radius = mo.ui.slider(
        start=3, stop=40, value=13, show_value=True, debounce=True, label="Radius"
    )

    mo.vstack([mo.md("# Hexify"), upload, radius])

    return radius, upload


@app.cell
def _(b64encode, convert_upload, mo, radius, upload):
    mo.stop(not upload.value)

    _svg = convert_upload(upload.contents(), radius.value)
    _url = "data:image/svg+xml;base64," + b64encode(_svg).decode()

    mo.vstack(
        [
            mo.image(_url, width="100%"),
            mo.download(data=_svg, filename="wallpaper.svg", label="Download SVG"),
        ]
    )

    return


if __name__ == "__main__":
    app.run()
