from pathlib import Path
import streamlit as st
from components.layout import chips, show_scene, story_step
from services.bacteria import DIVISIONS, FOOD, GUESSES, MINUTES, counts, elapsed
from services.formatting import decimal
from views.registry import go

SCENE = Path(__file__).parent.parent / "assets" / "bacterias.html"
MANY, FEW = counts(FOOD[0])[-1], counts(FOOD[1])[-1]

def show(food=FOOD[0], divisions=DIVISIONS, bar=True, slow=False):
    data = {"counts": counts(food, divisions), "bar": bar, "slow": slow, "time": food == FOOD[1]}
    show_scene(SCENE, data, 570 if bar else 465)

def _move(step):
    st.session_state["bac_passo"] = step

def _answer(name, value):
    st.session_state[name] = value

def _restart():
    for name in ("bac_padrao", "bac_palpite"):
        st.session_state.pop(name, None)
    _move(1)

def _next(label, step):
    st.button(label, type="primary", on_click=_move, args=(step,), key=f"bac_{step}")

def _choices(name, values):
    for value in values:
        st.button(decimal(value, 0), on_click=_answer, args=(name, value), key=f"{name}_{value}", width="stretch")

def _look():
    st.title("Olhe bem para esta bactéria", anchor=False)
    st.markdown("Ela cresce, se divide no meio e **vira duas**. Depois, as duas fazem o mesmo. E as quatro também.")
    show(divisions=3, bar=False, slow=True)
    _next("Continuar", 2)

def _pattern():
    st.title("Descubra o padrão", anchor=False)
    st.markdown("Quantas bactérias há depois de cada divisão? **Qual número vem depois?**")
    values, answer = counts(divisions=4), st.session_state.get("bac_padrao")
    right = values[-1]
    chips(values[:4] + (["?"] if answer is None else [right]), () if answer is None else (right,))
    if answer is None:
        _choices("bac_padrao", (10, 12, right))
        return
    st.markdown(f"**{'Isso mesmo!' if answer == right else f'Quase! É o {right}.'}** Cada bactéria vira duas, então o número sempre **dobra**:")
    chips([8, "×", 2, "=", right], (right,))
    _next("Agora, prever o futuro", 3)

def _predict():
    st.title("Use a matemática para prever", anchor=False)
    st.markdown(f"Começamos com **1** bactéria. Quantas haverá depois de **{DIVISIONS} divisões**?")
    answer = st.session_state.get("bac_palpite")
    if answer is None:
        _choices("bac_palpite", GUESSES)
        return
    hit = "Você acertou!" if answer == MANY else "Costuma surpreender mesmo: dobrar faz crescer muito rápido."
    st.markdown(f"Seu palpite: **{decimal(answer, 0)}**. {hit}")
    show()
    st.markdown(f"Não precisamos contar uma por uma. Basta dobrar **{DIVISIONS}** vezes:")
    chips(counts(), (MANY,))
    st.markdown(f"A bactéria *Escherichia coli* pode se dividir a cada **{MINUTES} minutos**, em condições ideais de laboratório. "
                f"Nesse ritmo, as {DIVISIONS} divisões levariam **{elapsed()}**.")
    _next("Isso continua para sempre?", 4)

def _limit():
    st.title("Isso continua para sempre?", anchor=False)
    st.markdown("**Não.** Mude a comida e veja a diferença.")
    food = st.radio("Comida", FOOD, key="bac_comida", horizontal=True, label_visibility="collapsed")
    show(food)
    if food == FOOD[0]:
        st.markdown(f"**Com comida de sobra, o número dobra sempre e chega a {decimal(MANY, 0)}.**")
    else:
        st.markdown(f"**Com pouca comida, no mesmo tempo, o crescimento vai parando e chega a só {FEW}.**")
    st.markdown("Na vida real, a comida e o oxigênio vão acabando, e os resíduos se acumulam. A matemática também descreve isso: "
                "a conta de **dobrar** ganha um **freio**, que aperta conforme o limite se aproxima.")
    st.caption("O limite de 100 bactérias é um número de exemplo.")
    _next("Ver a conclusão", 5)

def _end():
    st.title("O que você descobriu", anchor=False)
    st.markdown("**Na natureza:** cada bactéria se divide e vira duas.")
    st.markdown("**Na matemática:** cada divisão é uma multiplicação por 2.")
    st.markdown("**A matemática explica a natureza assim:** com uma regra simples, conseguimos prever um número enorme sem precisar contar.")
    st.subheader("E nas bactérias de verdade?", anchor=False)
    st.markdown("Um livro de microbiologia usa essa mesma conta de dobrar e descreve **quatro fases**: as bactérias se preparam, "
                "crescem depressa, param de aumentar e começam a morrer.")
    st.markdown("**O desenho mostra só uma parte.** Aqui, todas se dividem quase juntas e nenhuma morre. A regra é uma versão simples da realidade.")
    st.caption("Fonte: Parker e outros, 2016. O desenho é feito por contas e não é uma medição.")
    go("historias", "Ver as outras histórias")
    st.button("Ver de novo desde o começo", on_click=_restart, key="bac_reinicio")

def render():
    step = st.session_state.get("bac_passo", 1)
    story_step("Bactérias", step)
    (_look, _pattern, _predict, _limit, _end)[step - 1]()
