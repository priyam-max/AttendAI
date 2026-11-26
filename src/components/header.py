import base64
from pathlib import Path
import streamlit as st

_LOGO_PATH = Path(__file__).resolve().parents[2] / "assets" / "logo.png"


def _get_logo_data_uri() -> str:
    """Return the local Attend AI logo as a base64 data URI."""
    encoded = base64.b64encode(_LOGO_PATH.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def header_home():
    logo_uri = _get_logo_data_uri()
    st.markdown(
        f'<div style="display:flex; flex-direction:column; align-items:center; justify-content:center; margin-bottom:28px; margin-top:16px">'
        f'<img src="{logo_uri}" style="height:115px; margin-bottom:10px;" />'
        f'<h1 style="text-align:center; color:#FFFFFF; margin:0;">ATTEND AI</h1>'
        f'<p style="text-align:center; color:#E0E3FF; font-size:1.05rem; margin-top:6px; font-weight:500;">'
        f'Making Attendance Faster Using AI'
        f'</p>'
        f'</div>',
        unsafe_allow_html=True,
    )


def header_dashboard():
    logo_uri = _get_logo_data_uri()
    st.markdown(
        f'<div style="display:flex; align-items:center; justify-content:center; gap:12px">'
        f'<img src="{logo_uri}" style="height:76px;" />'
        f'<h2 style="text-align:left; color:#5865F2; margin:0;">ATTEND AI</h2>'
        f'</div>',
        unsafe_allow_html=True,
    )
