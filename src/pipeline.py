"""Pure theme filters: take a BGR uint8 image, return a new one of the same size.

Only light, color and texture change; nothing is moved or redrawn, so faces stay as they are.
"""

import cv2
import numpy as np


def _vignette(img: np.ndarray, strength: float) -> np.ndarray:
    """Darken toward the corners of a float image."""
    h, w = img.shape[:2]
    y, x = np.ogrid[-1 : 1 : h * 1j, -1 : 1 : w * 1j]
    falloff = 1 - strength * (x**2 + y**2) / 2
    return img * falloff[..., None].astype(np.float32)


def _grain(img: np.ndarray, sigma: float) -> np.ndarray:
    """Add film grain, seeded so the same photo gives the same result."""
    noise = np.random.default_rng(0).normal(0, sigma, img.shape[:2]).astype(np.float32)
    return img + noise[..., None]


def cyberpunk(img: np.ndarray) -> np.ndarray:
    f = img.astype(np.float32) / 255
    f = np.clip((f**1.6 - 0.5) * 1.2 + 0.46, 0, 1)  # night: darker, punchier
    luma = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)[..., None]
    # Teal shadows, pink highlights (BGR).
    f += (1 - luma) * np.float32([0.10, 0.03, -0.03]) + luma * np.float32([0.08, -0.10, 0.08])
    # Neon side lights: magenta from the left, cyan from the right.
    x = np.linspace(0, 1, img.shape[1], dtype=np.float32)[None, :, None]
    light = (1 - x) ** 2 * np.float32([0.6, 0.1, 0.9]) + x**2 * np.float32([0.9, 0.8, 0.1])
    light = light * (0.1 + 0.55 * np.sqrt(luma))  # keep a black sky black
    f = 1 - (1 - np.clip(f, 0, 1)) * (1 - light)
    # Glow around bright areas, sized to the photo.
    glow = cv2.GaussianBlur(np.clip(f - 0.65, 0, 1), (0, 0), max(img.shape[:2]) / 80)
    f = 1 - (1 - f) * (1 - np.clip(glow * 1.5, 0, 1))
    # Lens color fringing: shift red and blue apart.
    shift = max(1, img.shape[1] // 400)
    f[:, shift:, 2] = f[:, :-shift, 2].copy()
    f[:, :-shift, 0] = f[:, shift:, 0].copy()
    f = _vignette(f, 0.45)
    return (np.clip(f, 0, 1) * 255).astype(np.uint8)


def vintage(img: np.ndarray) -> np.ndarray:
    f = img.astype(np.float32) / 255
    sepia = cv2.transform(
        f, np.float32([[0.131, 0.534, 0.272], [0.168, 0.686, 0.349], [0.189, 0.769, 0.393]])
    )
    f = 0.45 * f + 0.55 * np.clip(sepia, 0, 1)
    f = f * 0.82 + 0.10  # faded: lifted blacks, softer whites
    f = _grain(_vignette(f, 0.5), 0.02)
    return (np.clip(f, 0, 1) * 255).astype(np.uint8)


def noir(img: np.ndarray) -> np.ndarray:
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.createCLAHE(clipLimit=1.2, tileGridSize=(8, 8)).apply(gray)
    f = np.clip((gray.astype(np.float32) / 255 - 0.5) * 1.35 + 0.46, 0, 1)
    f = _grain(_vignette(np.dstack([f, f, f]), 0.7), 0.015)
    return (np.clip(f, 0, 1) * 255).astype(np.uint8)


THEMES = {"cyberpunk": cyberpunk, "vintage": vintage, "noir": noir}
