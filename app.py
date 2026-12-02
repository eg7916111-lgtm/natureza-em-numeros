import streamlit as st
from components.layout import setup
from views.registry import build

st.set_page_config(page_title="Natureza em Números", layout="wide")
setup()
pages = build()
st.session_state["_pages"] = pages
st.navigation(list(pages.values()), position="top").run()
