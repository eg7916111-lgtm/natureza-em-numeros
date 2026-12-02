import streamlit as st
from components.layout import footer
from references.catalog import REFERENCES

def render():
    st.title("Referências", anchor=False)
    for ref in REFERENCES:
        st.markdown(f"{ref.abnt}\n\nFundamenta: {ref.supports}. [Fonte consultada]({ref.url}) "
                    f"em {ref.checked_on}.")
    footer()
