"""DPA Finance 360° : la plateforme, affichée en plein écran dans Streamlit."""
from pathlib import Path

import streamlit as st

ICI = Path(__file__).parent

st.set_page_config(
    page_title="DPA Finance 360°",
    page_icon=str(ICI / "icone.png"),
    layout="wide",
    initial_sidebar_state="collapsed",
)

# La plateforme occupe toute la fenêtre : on retire les marges et la barre de Streamlit.
st.html(
    """<style>
    html, body, .stApp {background: #0A0C10; overflow: hidden}
    header[data-testid="stHeader"], [data-testid="stToolbar"], footer {display: none !important}
    .block-container, [data-testid="stMainBlockContainer"] {padding: 0 !important; max-width: none !important}
    iframe {position: fixed; inset: 0; width: 100vw !important; height: 100vh !important;
            height: 100dvh !important; border: 0; z-index: 10}
    </style>"""
)


@st.cache_resource
def page() -> str:
    return (ICI / "index.html").read_text(encoding="utf-8")


st.iframe(page(), height=900)
