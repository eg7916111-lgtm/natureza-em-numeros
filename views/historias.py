import streamlit as st
from components.layout import area_tag, footer, scroll_top
from views.girassol import show
from views.registry import go

def render():
    scroll_top("Histórias")
    st.title("Histórias", anchor=False)
    st.markdown("Cada história mostra um padrão da natureza e a regra matemática que o explica.")
    with st.container(key="principal"):
        area_tag("Matemática")
        st.header("Fibonacci no girassol", anchor=False)
        st.markdown("**A história principal.** Por que as sementes formam espirais? Conte e descubra uma sequência famosa.")
        go("girassol", "Começar por Fibonacci")
        show()
    with st.container(key="outra_bacterias"):
        area_tag("Biologia")
        st.header("De uma bactéria a mais de mil", anchor=False)
        st.markdown("Uma bactéria vira duas, e as duas viram quatro. Preveja quantas serão.")
        go("bacterias", "Ver a história das bactérias")
    with st.container(key="outra_bebida"):
        area_tag("Física")
        st.header("A bebida que esfria", anchor=False)
        st.markdown("Uma bebida quente segue uma regra ao esfriar. Descubra qual e preveja a temperatura.")
        go("bebida", "Ver a história da bebida quente")
    with st.container(key="outra_poca"):
        area_tag("Química")
        st.header("A poça que vira sal", anchor=False)
        st.markdown("A água do mar seca ao sol e o sal fica. Preveja o quanto ela fica salgada e descubra quando surgem os cristais.")
        go("poca", "Ver a história da poça de mar")
    footer()
