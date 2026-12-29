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
def page(version: float) -> str:
    """La page est relue dès que le fichier change."""
    return (ICI / "index.html").read_text(encoding="utf-8")


@st.cache_resource
def films(version: float) -> None:
    """Le film est envoyé en morceaux (.part-a, .part-b…) : on le recolle au premier démarrage."""
    for debut in (ICI / "static").glob("*.mp4.part-a"):
        film = debut.with_suffix("")
        parts = sorted(debut.parent.glob(film.name + ".part-*"))
        if film.exists() and film.stat().st_size == sum(p.stat().st_size for p in parts):
            continue
        tmp = film.with_suffix(".tmp")
        with tmp.open("wb") as sortie:
            for p in parts:
                sortie.write(p.read_bytes())
        tmp.replace(film)


films(max((p.stat().st_mtime for p in (ICI / "static").glob("*.part-*")), default=0))
st.iframe(page((ICI / "index.html").stat().st_mtime), height=900)
