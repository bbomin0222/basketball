from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="농구공 제조 공장", page_icon="🏀", layout="wide")

# Streamlit 기본 여백/헤더를 없애서 게임이 화면을 꽉 채우게 함
st.markdown(
    """
    <style>
    header, footer, #MainMenu {visibility: hidden;}
    .block-container {padding: 0 !important; max-width: 100% !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=900, scrolling=False)
