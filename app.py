"""
PM·ESGARI — Host de Streamlit
─────────────────────────────────────────────────────────────────────────────
Streamlit aquí solo SIRVE la plataforma a pantalla completa. La persistencia
compartida la maneja la propia app vía Google Apps Script (ver carpeta apps_script).

Para compartir:
  streamlit run app.py            # local
  o despliega el repo en https://streamlit.io/cloud  (Community Cloud, gratis)

Secrets opcionales (Streamlit Cloud → Settings → Secrets):
  APP_PASSWORD = "esgari123"      # si lo defines, pide contraseña antes de entrar
  EMBED_HEIGHT = 1000             # alto del lienzo en px (opcional)
"""
from __future__ import annotations

from pathlib import Path
from typing import Any

import streamlit as st
import streamlit.components.v1 as components

APP_DIR = Path(__file__).parent
HTML_FILE = APP_DIR / "frontend" / "pm_esgari_app.html"

st.set_page_config(
    page_title="PM·ESGARI — Project Manager",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def get_secret(key: str, default: Any = None) -> Any:
    try:
        return st.secrets.get(key, default)
    except Exception:
        return default


# Quita el cromado de Streamlit para que se vea como app dedicada.
st.markdown(
    """
    <style>
      header, footer, #MainMenu {visibility: hidden;}
      .stApp {background: #FAFAFA;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
      div[data-testid="stToolbar"] {display: none;}
      iframe {border: none !important;}
    </style>
    """,
    unsafe_allow_html=True,
)


def require_password() -> bool:
    password = get_secret("APP_PASSWORD")
    if not password:
        return True
    if st.session_state.get("authenticated"):
        return True
    st.title("PM·ESGARI")
    st.caption("Acceso privado")
    entered = st.text_input("Contraseña", type="password")
    if st.button("Entrar", type="primary"):
        if entered == password:
            st.session_state["authenticated"] = True
            st.rerun()
        else:
            st.error("Contraseña incorrecta")
    return False


if not require_password():
    st.stop()

if not HTML_FILE.exists():
    st.error(f"No se encontró la plataforma en: {HTML_FILE}")
    st.stop()

height = int(get_secret("EMBED_HEIGHT", 1000) or 1000)
html = HTML_FILE.read_text(encoding="utf-8")
components.html(html, height=height, scrolling=True)
