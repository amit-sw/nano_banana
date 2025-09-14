import os
from typing import List, Optional

import streamlit as st


PAGE_TITLE = "Nano Banana Image Generator"


def _nano_banana_generate_images(
    prompt: str,
    api_url: str,
    size: str,
    count: int,
    api_key: Optional[str] = None,
) -> List[bytes]:
    import base64
    import json
    import requests

    url = api_url.rstrip("/")
    endpoint = f"{url}/v1/images:generate"
    headers = {"Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    payload = {
        "prompt": prompt,
        "size": size,
        "n": count,
    }

    resp = requests.post(endpoint, headers=headers, data=json.dumps(payload), timeout=120)
    resp.raise_for_status()
    data = resp.json()

    images: List[bytes] = []
    items = data.get("images") or data.get("data") or []
    for item in items:
        if not isinstance(item, dict):
            continue
        b64 = item.get("b64_json") or item.get("image_base64") or item.get("image")
        if b64:
            images.append(base64.b64decode(b64))
    return images


def main():
    st.set_page_config(page_title=PAGE_TITLE, page_icon="🍌", layout="centered")
    st.title(PAGE_TITLE)

    with st.sidebar:
        st.subheader("Nano Banana API")
        # Defaults from Streamlit secrets or env
        nb_url_secret = None
        nb_key_secret = None
        try:
            nb_url_secret = st.secrets["nano_banana"]["url"]
        except Exception:
            pass
        try:
            nb_key_secret = st.secrets["nano_banana"]["api_key"]
        except Exception:
            pass

        api_url = st.text_input(
            "Base URL",
            value=(os.getenv("NANO_BANANA_URL") or nb_url_secret or "http://localhost:8080"),
        )
        api_key = st.text_input(
            "API Key",
            value=(os.getenv("NANO_BANANA_API_KEY") or nb_key_secret or ""),
            type="password",
            help="Read from .streamlit/secrets.toml under [nano_banana].",
        )

        size = st.selectbox("Image Size", ["1024x1024", "768x768", "512x512"], index=0)
        count = st.slider("Number of images", min_value=1, max_value=4, value=1)

    prompt = st.text_area(
        "Describe the image you want:",
        height=120,
        placeholder="A watercolor painting of a banana rocket ship blasting off at sunrise",
    )
    generate = st.button("Generate Image", type="primary", use_container_width=True)

    if generate:
        if not prompt.strip():
            st.warning("Please enter a prompt.")
            return

        try:
            with st.spinner("Generating image(s)..."):
                images = _nano_banana_generate_images(
                    prompt=prompt,
                    api_url=api_url,
                    size=size,
                    count=count,
                    api_key=api_key or None,
                )

            if not images:
                st.info("No images were returned by Nano Banana.")
                return

            cols = st.columns(len(images)) if len(images) > 1 else [st]
            for idx, (img_bytes, col) in enumerate(zip(images, cols)):
                with col:
                    st.image(img_bytes, caption=f"Image {idx+1}", use_column_width=True)
                    st.download_button(
                        label="Download PNG",
                        data=img_bytes,
                        file_name=f"nano_banana_{idx+1}.png",
                        mime="image/png",
                        use_container_width=True,
                    )
        except Exception as e:
            st.error(f"Generation failed: {e}")


if __name__ == "__main__":
    main()

