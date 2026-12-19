"""Image I/O (from the document scanner)."""

from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageOps

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}


def load_image(path: str | Path) -> np.ndarray:
    """Load an image as BGR, applying the EXIF orientation set by phone cameras.

    Pillow is used because cv2.imread fails on non-ASCII (e.g. Arabic) paths on Windows.
    """
    with Image.open(path) as img:
        rgb = ImageOps.exif_transpose(img).convert("RGB")
        return cv2.cvtColor(np.array(rgb), cv2.COLOR_RGB2BGR)


def save_image(path: str | Path, image: np.ndarray) -> None:
    """Save a grayscale or BGR image, creating parent folders as needed."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if image.ndim == 3:
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    Image.fromarray(image).save(path)


def list_images(folder: str | Path) -> list[Path]:
    """Return the image files directly inside a folder, sorted by name."""
    return sorted(
        p for p in Path(folder).iterdir() if p.is_file() and p.suffix.lower() in IMAGE_EXTENSIONS
    )
