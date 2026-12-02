import streamlit as st
from components.layout import footer
from content.about import SECTIONS
from views.registry import PAGES

AVALIADORES = ("e_se", "metodologia", "glossario", "referencias")

def render():
    st.title("Sobre o projeto", anchor=False)
    st.markdown("**Natureza em Números:** Laboratório Virtual de Modelagem e Simulação Matemática de Fenômenos Naturais.")
    st.markdown("Este site conta, com histórias curtas, como a matemática aparece em coisas do dia a dia. "
                "É um trabalho escolar.")
    st.markdown("Os desenhos das histórias e as imagens do vídeo não são fotos nem filmagens: foram feitos por contas matemáticas.")
    with st.expander("Para professores e avaliadores"):
        st.markdown("A parte completa do trabalho: método, validação dos cálculos e fontes. Os experimentos ficam na aba **Experimentos**.")
        for name, text in SECTIONS.items():
            st.markdown(f"**{name}**")
            st.markdown(text)
        for name in AVALIADORES:
            if "_pages" in st.session_state:
                st.page_link(st.session_state["_pages"][name], label=PAGES[name])
    footer()
