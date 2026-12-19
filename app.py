"""Streamlit UI. Run: streamlit run app.py"""

from pathlib import Path

import cv2
import streamlit as st

from src import pipeline
from src.utils import load_image


def main() -> None:
    st.title("Photo Themes")
    upload = st.file_uploader("Photo", type=["jpg", "jpeg", "png", "bmp", "tif", "tiff", "webp"])
    if upload is None:
        return
    try:
        image = load_image(upload)
    except (OSError, ValueError):
        st.error("Could not read that image.")
        return

    theme = st.radio("Theme", list(pipeline.THEMES), format_func=str.title, horizontal=True)
    output = pipeline.THEMES[theme](image)
    before, after = st.columns(2)
    before.image(image, channels="BGR", caption="Original")
    after.image(output, channels="BGR", caption=theme.title())
    st.download_button(
        "Download",
        cv2.imencode(".png", output)[1].tobytes(),
        file_name=f"{Path(upload.name).stem}_{theme}.png",
        mime="image/png",
    )


if __name__ == "__main__":
    main()
