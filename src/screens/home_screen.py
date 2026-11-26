import streamlit as st
from src.components.header import header_home
from src.components.footer import footer_home
from src.ui.base_layout import style_base_layout, style_background_home


def _mascot_img(url: str, max_height: int = 112):
    """Render a centered mascot image without Streamlit's fullscreen toolbar."""
    st.markdown(
        f'<div style="height:116px; display:flex; align-items:center; justify-content:center; margin:0.25rem 0;">'
        f'<img src="{url}" style="max-height:{max_height}px; width:auto; object-fit:contain;" />'
        f'</div>',
        unsafe_allow_html=True,
    )


def home_screen():
    header_home()
    style_background_home()
    style_base_layout()

    col1, col2 = st.columns(2, gap="large", vertical_alignment="center")

    with col1:
        st.header("I'm Student")
        _mascot_img("https://i.ibb.co/844D9Lrt/mascot-student.png")
        if st.button("Student Portal", type="primary", icon=":material/arrow_outward:", icon_position="right", width="stretch"):
            st.session_state["login_type"] = "student"
            st.rerun()

    with col2:
        st.header("I'm Teacher")
        _mascot_img("https://i.ibb.co/CsmQQV6X/mascot-prof.png")
        if st.button("Teacher Portal", type="primary", icon=":material/arrow_outward:", icon_position="right", width="stretch"):
            st.session_state["login_type"] = "teacher"
            st.rerun()

    footer_home()
