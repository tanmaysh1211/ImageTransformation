import streamlit as st

st.set_page_config(
    page_title="Image Transformer",
    page_icon="🖼️",
    layout="wide",
    initial_sidebar_state="expanded",
)

from utils.ui import render_sidebar, render_main


def main():
    render_sidebar()
    render_main()


if __name__ == "__main__":
    main()