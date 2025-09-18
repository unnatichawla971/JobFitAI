"""
Themes.py
Contains predefined UI themes and a function to apply them in Streamlit.
"""



import streamlit as st

# Predefined UI themes with background, sidebar, and text colors
themes = {
    "Classic Light": {
        "bg": "#f5f5f5",
        "sidebar": "#e0e0e0",
        "text": "#000000",
    },
    "Classic Dark": {
        "bg": "#1e1e1e",
        "sidebar": "#121212",
        "text": "#A9A9A9",
    },
    "Midnight Neon": {
        "bg": "#1a1a2e",
        "sidebar": "#16213e",
        "text": "#00feba",
    },
    "Desert Sand": {
        "bg": "#f7f4ef",
        "sidebar": "#d9cbbd",
        "text": "#6e5c4a",
    },
    "Ocean Breeze": {
        "bg": "#c9f0f2",
        "sidebar": "#5bc0be",
        "text": "#013a44",
    },
}


def apply_theme(theme):
    """Apply the selected theme by injecting custom CSS into the Streamlit app."""

    bg_color = theme["bg"]
    sidebar_color = theme["sidebar"]
    text_color = theme["text"]

    st.markdown(
        f"""
        <style>
            /* App background with smooth transition */
            .stApp {{
                background-color: {bg_color};
                transition: background-color 1.5s ease, color 1.5s ease;
            }}

            /* Sidebar styling */
            section[data-testid="stSidebar"] {{
                background-color: {sidebar_color};
                padding: 1rem 2rem 10rem 2rem;
                border-radius: 10px;
                transition: background-color 1.5s ease, color 1.5s ease;
            }}

            /* Text color applied to main content */
            html, body, h1, h2, h3, h4, h5, h6, p, span, div, li, ul, ol, a, 
            label, button, input, select, textarea {{
                color: {text_color} !important;
            }}

            /* Force text color in app container */
            .stApp * {{
                color: {text_color} !important;
            }}

            /* Force text color in sidebar */
            section[data-testid="stSidebar"] * {{
                color: {text_color} !important;
            }}
        </style>
        """,
        unsafe_allow_html=True,
    )
