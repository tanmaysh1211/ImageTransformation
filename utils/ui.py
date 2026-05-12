import io
import numpy as np
import streamlit as st
from PIL import Image

from utils.transforms import apply_all_transforms
from utils.effects import apply_effect


def render_sidebar():
    st.sidebar.markdown("## ⚙️ Transform Controls")
    st.sidebar.markdown("---")

    with st.sidebar.expander("🎨  Effects", expanded=False):
        st.selectbox(
            "Choose Effect",
            ["None", "Grayscale", "Gaussian Blur", "Canny Edge Detection", "HSV", "LAB"],
            key="effect",
        )
        if st.session_state.get("effect") == "Gaussian Blur":
            st.slider("Blur Kernel Size (odd)", 1, 31, 5, step=2, key="blur_ksize")
        if st.session_state.get("effect") == "Canny Edge Detection":
            st.slider("Threshold 1", 0, 300, 100, key="canny_t1")
            st.slider("Threshold 2", 0, 300, 200, key="canny_t2")

    with st.sidebar.expander("🔄  Rotate", expanded=False):
        st.slider("Rotate (degrees)", -180, 180, 0, key="rotate_deg")

    with st.sidebar.expander("🔃  Flip", expanded=False):
        st.checkbox("Flip Horizontally", key="flip_h")
        st.checkbox("Flip Vertically",   key="flip_v")

    with st.sidebar.expander("📐  Shear & Translate", expanded=False):
        st.slider("Shear X",          -0.50, 0.50, 0.0, step=0.01, key="shear_x")
        st.slider("Shear Y",          -0.50, 0.50, 0.0, step=0.01, key="shear_y")
        st.slider("Translate X (px)", -200,  200,  0,               key="trans_x")
        st.slider("Translate Y (px)", -200,  200,  0,               key="trans_y")

    with st.sidebar.expander("✂️  Crop", expanded=False):
        st.checkbox("Enable Cropping", key="enable_crop")
        if st.session_state.get("enable_crop"):
            img   = st.session_state.get("uploaded_image")
            h_max = img.shape[0] // 2 if img is not None else 500
            w_max = img.shape[1] // 2 if img is not None else 500
            st.slider("Crop Top (px)",    0, h_max, 0, key="crop_top")
            st.slider("Crop Bottom (px)", 0, h_max, 0, key="crop_bot")
            st.slider("Crop Left (px)",   0, w_max, 0, key="crop_left")
            st.slider("Crop Right (px)",  0, w_max, 0, key="crop_right")


def render_main():
    st.markdown("## 🖼️ Image Transformer")
    st.markdown("##### 📤 Upload an Image")

    uploaded = st.file_uploader(
        "Drag and drop • JPG, JPEG, PNG • max 200 MB",
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed",
    )

    if uploaded is None:
        st.info("📌 Upload an image to get started.")
        return

    pil_img = Image.open(uploaded).convert("RGB")
    img_np  = np.array(pil_img)
    st.session_state["uploaded_image"] = img_np

    params = {
        "effect":      st.session_state.get("effect",      "None"),
        "blur_ksize":  st.session_state.get("blur_ksize",  5),
        "canny_t1":    st.session_state.get("canny_t1",    100),
        "canny_t2":    st.session_state.get("canny_t2",    200),
        "rotate_deg":  st.session_state.get("rotate_deg",  0),
        "flip_h":      st.session_state.get("flip_h",      False),
        "flip_v":      st.session_state.get("flip_v",      False),
        "shear_x":     st.session_state.get("shear_x",     0.0),
        "shear_y":     st.session_state.get("shear_y",     0.0),
        "trans_x":     st.session_state.get("trans_x",     0),
        "trans_y":     st.session_state.get("trans_y",     0),
        "enable_crop": st.session_state.get("enable_crop", False),
        "crop_top":    st.session_state.get("crop_top",    0),
        "crop_bot":    st.session_state.get("crop_bot",    0),
        "crop_left":   st.session_state.get("crop_left",   0),
        "crop_right":  st.session_state.get("crop_right",  0),
    }

    transformed = apply_all_transforms(img_np.copy(), params)
    transformed = apply_effect(transformed, params)

    h,  w  = img_np.shape[:2]
    th, tw = transformed.shape[:2]

    col1, col2 = st.columns(2)
    with col1:
        st.image(img_np,      caption=f"Original Image | {w}×{h}",      use_container_width=True)
    with col2:
        st.image(transformed, caption=f"Transformed Image | {tw}×{th}", use_container_width=True)

    st.markdown("---")
    buf = io.BytesIO()
    Image.fromarray(transformed).save(buf, format="PNG")
    st.download_button(
        label="⬇️  Download Transformed Image",
        data=buf.getvalue(),
        file_name="transformed.png",
        mime="image/png",
    )