import streamlit as st
from components.layout import footer
from content.glossary import TERMS

def render():
    st.title("Glossário", anchor=False)
    st.markdown("O significado das palavras usadas no laboratório, em linguagem simples.")
    for term, meaning in TERMS.items():
        st.markdown(f"**{term}**  \n{meaning}")
    footer()
