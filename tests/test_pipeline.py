import numpy as np
import pytest

from src import pipeline
from src.cli import main
from src.utils import load_image, save_image


@pytest.mark.parametrize("name", pipeline.THEMES)
@pytest.mark.parametrize("shape", [(120, 160, 3), (3, 2, 3)])
def test_theme_keeps_size_and_input(name, shape):
    image = np.random.default_rng(1).integers(0, 256, shape, np.uint8)
    original = image.copy()
    output = pipeline.THEMES[name](image)
    assert output.shape == image.shape and output.dtype == np.uint8
    assert np.array_equal(image, original)
    assert not np.array_equal(output, image)


def test_theme_colors():
    gray = np.full((100, 100, 3), 128, np.uint8)
    b, g, r = pipeline.noir(gray)[50, 50]
    assert b == g == r
    b, g, r = pipeline.vintage(gray)[50, 50]
    assert r > b
    neon = pipeline.cyberpunk(gray)
    assert neon[50, 5, 2] > neon[50, 95, 2]  # redder on the left
    assert neon[50, 95, 1] > neon[50, 5, 1]  # greener (cyan) on the right


def test_cli_folder_with_arabic_name_and_bad_file(tmp_path):
    save_image(tmp_path / "in" / "صورة.png", np.full((40, 50, 3), 90, np.uint8))
    (tmp_path / "in" / "bad.jpg").write_bytes(b"not an image")
    assert main([str(tmp_path / "in"), "-o", str(tmp_path / "out")]) == 1
    assert len(list((tmp_path / "out").iterdir())) == 3
    assert load_image(tmp_path / "out" / "صورة_png_noir.png").shape == (40, 50, 3)
