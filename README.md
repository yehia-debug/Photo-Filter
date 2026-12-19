# Photo Themes

Turn a photo into a cyberpunk, vintage or noir version of itself. It uses plain OpenCV filters
(color, light, glow and grain), so nothing is redrawn and faces keep their shape. It runs on your own
computer and your photos are never uploaded.

## Demo

![An apple photo shown next to its cyberpunk, vintage and noir versions](docs/demo.gif)

Demo photo: [an apple from Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Apple-2924531_1920.jpg), CC0.

## Quick start

1. Install [Python 3.12 or newer](https://www.python.org/downloads/).
   On Windows, tick **Add python.exe to PATH** in the installer.
2. On this GitHub page, click **Code** > **Download ZIP**, then unzip it.
3. Start it:
   - **Windows:** double-click `run.bat`.
     If Windows shows "Windows protected your PC", click **More info** > **Run anyway**.
   - **Mac / Linux:** run `sh run.sh` in a terminal in this folder.
4. In the page that opens, upload a photo, pick a theme and click **Download**.

The first start downloads the requirements and takes a few minutes.

## Command line

After the first start, put photos in `data/raw` and run (results go to `data/output`):

```
.venv\Scripts\python -m src.cli
.venv\Scripts\python -m src.cli photo.jpg --theme noir
```

On Mac / Linux use `.venv/bin/python`.

## License

[MIT](LICENSE)
