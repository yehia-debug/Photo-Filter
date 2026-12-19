"""Apply a theme to one photo or a folder.

Usage:
    python -m src.cli                              # data/raw, all themes
    python -m src.cli photo.jpg --theme cyberpunk
"""

import argparse
import sys
from pathlib import Path

import cv2

from src import pipeline
from src.utils import list_images, load_image, save_image


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m src.cli", description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, default=Path("data/raw"))
    parser.add_argument("-o", "--output", type=Path, default=Path("data/output"))
    parser.add_argument("--theme", choices=[*pipeline.THEMES, "all"], default="all")
    args = parser.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")

    if args.input.is_dir():
        paths = list_images(args.input)
    elif args.input.is_file():
        paths = [args.input]
    else:
        parser.error(f"input not found: {args.input}")
    if not paths:
        print(f"No images found in {args.input}")
        return 1

    themes = list(pipeline.THEMES) if args.theme == "all" else [args.theme]
    failed = 0
    for path in paths:
        try:
            image = load_image(path)
            for theme in themes:
                # The extension is kept in the name so a.jpg and a.png don't collide.
                name = f"{path.stem}_{path.suffix[1:].lower()}_{theme}.png"
                save_image(args.output / name, pipeline.THEMES[theme](image))
                print(f"OK    {path.name} -> {args.output / name}")
        except (OSError, ValueError, cv2.error) as error:
            failed += 1
            print(f"FAIL  {path.name}: {error}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
