import streamlit as st
from components.layout import area_tag, footer
from content.leigos import LEIGOS
from views.areas import SIMULATIONS
from views.inicio import AREAS
from views.registry import go

PREFIX = {"crescimento": "pop", "predadores": "lv", "doencas": "sir", "movimento": "mov", "ondas": "wav", "calor": "heat",
          "cinetica": "kin", "arrhenius": "arr", "diluicao": "dil", "fibonacci": "fib", "fractais": "fra", "caos": "cha"}
STEPS = (("1", "Escolha uma situação", "Cada experimento tem situações prontas. Comece por uma delas."),
         ("2", "Mude os valores", "Use os controles para mudar um número de cada vez e selecione o botão para calcular."),
         ("3", "Leia o resultado", "Um texto explica o que aconteceu, e os gráficos mostram como tudo mudou."))

def render():
    st.title("Experimentos", anchor=False)
    st.markdown("Um experimento, aqui, é feito no computador: você muda os valores e vê o que acontece, sem precisar de "
                "laboratório nem de material. São **12 experimentos** de quatro áreas. Não é preciso saber nada antes: "
                "cada um começa explicando o assunto em palavras simples.")
    with st.container(key="passos", horizontal=True):
        for number, title, text in STEPS:
            with st.container(key=f"passo_{number}"):
                st.html(f'<p class="passo-n">{number}</p><p class="passo-t">{title}</p><p class="passo-x">{text}</p>')
    for index, (area, text) in enumerate(AREAS.items()):
        with st.container(key=f"area_{index}"):
            area_tag(area)
            st.markdown(text)
            for column, (name, (title, _)) in zip(st.columns(3, gap="medium"), SIMULATIONS[area].items()):
                with column, st.container(key=f"exp_{name}"):
                    st.subheader(title, anchor=False)
                    st.markdown(LEIGOS[PREFIX[name]]["resumo"])
                    go(name, "Abrir experimento")
    footer()
