
import streamlit as st


def style_background_home():
    """Apply vibrant indigo background and soft lavender portal cards."""
    st.markdown(
        """
        <style>
            .stApp {
                background: linear-gradient(160deg, #5865F2 0%, #4752C4 100%) !important;
            }

            .stApp div[data-testid="stColumn"] {
                background-color: #E0E3FF !important;
                padding: 1.75rem 1.75rem 1.5rem 1.75rem !important;
                border-radius: 2rem !important;
                border: 2px solid rgba(255, 255, 255, 0.6) !important;
                box-shadow: 0 18px 38px rgba(15, 23, 42, 0.22) !important;
                transition: transform 0.2s ease, box-shadow 0.2s ease !important;
                display: flex !important;
                flex-direction: column !important;
                justify-content: space-between !important;
            }

            .stApp div[data-testid="stColumn"] > div {
                width: 100% !important;
            }

            .stApp div[data-testid="stColumn"] div[data-testid="stVerticalBlock"] {
                gap: 0.75rem !important;
                align-items: center !important;
                text-align: center !important;
            }

            .stApp div[data-testid="stColumn"] div[data-testid="stImage"] {
                display: flex !important;
                justify-content: center !important;
                align-items: center !important;
                height: 116px !important;
                margin: 0.25rem 0 !important;
            }

            .stApp div[data-testid="stColumn"] div[data-testid="stImage"] img {
                max-height: 112px !important;
                width: auto !important;
                object-fit: contain !important;
            }

            .stApp div[data-testid="stColumn"]:hover {
                transform: translateY(-3px);
                box-shadow: 0 24px 46px rgba(15, 23, 42, 0.28) !important;
            }

            .stApp div[data-testid="stColumn"] h2 {
                color: #1E293B !important;
                text-align: center !important;
                margin-bottom: 0 !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_background_dashboard():
    """Apply soft lavender surface for dashboard and auth screens."""
    st.markdown(
        """
        <style>
            .stApp {
                background: #E0E3FF !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def style_base_layout():
    """Apply modern Plus Jakarta Sans & Outfit typography and button styling."""
    st.markdown(
        """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap');

            /* Hide Top Bar of streamlit & image fullscreen button */
            #MainMenu, footer, header,
            button[title="View fullscreen"],
            div[data-testid="stElementToolbar"] {
                display: none !important;
                visibility: hidden !important;
            }

            .block-container {
                padding-top: 1.5rem !important;
                max-width: 980px !important;
            }

            html, body, [class*="css"] {
                font-family: 'Outfit', sans-serif;
            }

            h1 {
                font-family: 'Plus Jakarta Sans', sans-serif !important;
                font-size: 3rem !important;
                font-weight: 800 !important;
                letter-spacing: -0.03em !important;
                line-height: 1.08 !important;
                margin-bottom: 0.25rem !important;
            }

            h2 {
                font-family: 'Plus Jakarta Sans', sans-serif !important;
                font-size: 1.85rem !important;
                font-weight: 800 !important;
                letter-spacing: -0.02em !important;
                line-height: 1.15 !important;
                margin-bottom: 0.5rem !important;
            }

            h3, h4, p, label, button {
                font-family: 'Outfit', sans-serif !important;
            }

            button {
                border-radius: 1.25rem !important;
                background-color: #5865F2 !important;
                color: white !important;
                font-weight: 600 !important;
                padding: 10px 22px !important;
                border: none !important;
                box-shadow: 0 6px 16px rgba(88, 101, 242, 0.28) !important;
                transition: transform 0.2s ease, box-shadow 0.2s ease !important;
            }

            button[kind="secondary"] {
                border-radius: 1.25rem !important;
                background-color: #EB459E !important;
                color: white !important;
                font-weight: 600 !important;
                padding: 10px 22px !important;
                border: none !important;
                box-shadow: 0 6px 16px rgba(235, 69, 158, 0.28) !important;
                transition: transform 0.2s ease, box-shadow 0.2s ease !important;
            }

            button[kind="tertiary"] {
                border-radius: 1.25rem !important;
                background-color: #1E293B !important;
                color: white !important;
                font-weight: 600 !important;
                padding: 10px 22px !important;
                border: none !important;
                box-shadow: 0 4px 12px rgba(15, 23, 42, 0.2) !important;
                transition: transform 0.2s ease, box-shadow 0.2s ease !important;
            }

            button:hover:not(:disabled) {
                transform: translateY(-2px) scale(1.02) !important;
            }
        </style>
        """,
        unsafe_allow_html=True,
    )

