import streamlit as st
from components.layout import area_tag, footer
from views.areas import SIMULATIONS
from views.inicio import AREAS
from views.registry import go

def render():
    st.title("Laboratório virtual", anchor=False)
    st.markdown("Uma simulação é uma experiência feita no computador: você muda os valores e vê o que acontece.")
    for index, (area, text) in enumerate(AREAS.items()):
        with st.container(key=f"area_{index}"):
            area_tag(area)
            st.markdown(text)
            for column, (name, (title, description)) in zip(st.columns(3), SIMULATIONS[area].items()):
                with column:
                    st.markdown(description)
                    go(name, title)
    footer()
