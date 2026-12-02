from pathlib import Path
import streamlit as st
from components.layout import chips, show_scene, story_step
from services.drink import BIG, GUESSES, HALF, MEASURED_ROOM, ROOM, SMALL, START, TOTAL, curve, gaps, measured, predicted, real
from views.registry import go

SCENE = Path(__file__).parent.parent / "assets" / "bebida.html"
LAST = gaps()[-1]
FINAL = ROOM + LAST

def show(lines, room=ROOM):
    data = {"lines": lines, "room": room}
    show_scene(SCENE, data, 570)

def _move(step):
    st.session_state["beb_passo"] = step

def _answer(name, value):
    st.session_state[name] = value

def _restart():
    for name in ("beb_padrao", "beb_palpite", "beb_copo"):
        st.session_state.pop(name, None)
    _move(1)

def _next(label, step):
    st.button(label, type="primary", on_click=_move, args=(step,), key=f"beb_{step}")

def _choices(name, values, unit=""):
    for value in values:
        st.button(f"{value}{unit}", on_click=_answer, args=(name, value), key=f"{name}_{value}", width="stretch")

def _look():
    st.title("Olhe bem para esta bebida", anchor=False)
    st.markdown("O calor sai da bebida e vai para a sala. Repare no termômetro: ela esfria **depressa no começo** e **mais devagar depois**.")
    show([curve(2 * HALF)])
    _next("Continuar", 2)

def _pattern():
    st.title("Descubra o padrão", anchor=False)
    st.markdown(f"A sala está a {ROOM} °C e a bebida começa a {START} °C. Ela está **{START - ROOM} graus mais quente** que a sala.")
    st.markdown(f"Veja quantos graus a mais ela tem, a cada {HALF} minutos. **Qual número vem depois?**")
    values, answer = gaps(3), st.session_state.get("beb_padrao")
    right = values[-1]
    chips(values[:3] + (["?"] if answer is None else [right]), () if answer is None else (right,))
    if answer is None:
        _choices("beb_padrao", (0, right, 12))
        return
    st.markdown(f"**{'Isso mesmo!' if answer == right else f'Quase! É o {right}.'}** A diferença para a sala cai sempre pela **metade**:")
    chips([values[2], "÷", 2, "=", right], (right,))
    _next("Agora, prever o futuro", 3)

def _predict():
    st.title("Use a matemática para prever", anchor=False)
    st.markdown(f"A bebida começou a {START} °C, numa sala a {ROOM} °C. **Qual será a temperatura dela depois de {TOTAL} minutos?**")
    answer = st.session_state.get("beb_palpite")
    if answer is None:
        _choices("beb_palpite", GUESSES, " °C")
        return
    hit = "Você acertou!" if answer == FINAL else "Ela chega mais perto da sala, mas não fica mais fria que a sala." if answer < ROOM else "Ela esfria um pouco mais que isso."
    st.markdown(f"Seu palpite: **{answer} °C**. {hit}")
    show([curve()])
    st.markdown(f"Cada {HALF} minutos cortam a diferença pela metade. Em {TOTAL} minutos, são {TOTAL // HALF} cortes:")
    chips(gaps(), (LAST,))
    st.markdown("Depois, é só somar a temperatura da sala:")
    chips([ROOM, "+", LAST, "=", f"{FINAL} °C"], (f"{FINAL} °C",))
    st.markdown("**Metade de metade de metade...** A diferença fica cada vez menor, e a bebida vai se aproximando da temperatura da sala.")
    st.caption(f"Os {START} °C, os {ROOM} °C e os {HALF} minutos são números de exemplo.")
    _next("E se tiver mais bebida?", 4)

def _change():
    st.title("E se tiver mais bebida?", anchor=False)
    st.markdown("Duas porções de água começam a 100 °C, na mesma sala. Uma tem **100 ml** e a outra, **800 ml**. **Qual esfria mais depressa?**")
    answer = st.session_state.get("beb_copo")
    if answer is None:
        _choices("beb_copo", (SMALL, BIG))
        return
    small, big = real(30)
    st.markdown(f"**{'Isso mesmo!' if answer == SMALL else 'Foi o contrário!'}** A água de 100 ml esfriou mais depressa. "
                f"Depois de 30 minutos, ela estava a **{small} °C**, e a de 800 ml ainda estava a **{big} °C**.")
    show(measured(), MEASURED_ROOM)
    st.markdown("Mais água guarda mais calor e demora mais para esfriar. **O ritmo muda, mas as duas fazem o mesmo caminho:** "
                "depressa no começo, devagar depois.")
    st.caption("Estes números foram medidos de verdade, em um experimento com água (Gieseking, 2014). A sala estava a 23 °C. "
               "O desenho usa as medidas de 5 em 5 minutos e liga uma à outra.")
    _next("Ver a conclusão", 5)

def _end():
    st.title("O que você descobriu", anchor=False)
    st.markdown("**Na natureza:** o calor passa do que está mais quente para o que está mais frio.")
    st.markdown("**Na matemática:** em tempos iguais, a diferença de temperatura é dividida pelo mesmo número.")
    st.markdown("**A matemática explica a natureza assim:** com essa regra, prevemos a temperatura antes de medir. "
                "Ela se chama **lei do resfriamento de Newton**.")
    st.subheader("E na água de verdade?", anchor=False)
    st.markdown("Compare a regra com o que o termômetro marcou nos 800 ml de água:")
    for minute in (30, 60):
        st.markdown(f"**Depois de {minute} minutos:** a regra dá **{predicted(minute)} °C**. O termômetro marcou **{real(minute)[1]} °C**.")
    st.markdown("**A regra chega perto, mas não acerta sempre.** No experimento, a água esfriou mais depressa que a regra no começo e mais devagar no fim. "
                "Um dos motivos é que a água muito quente evapora bastante, e isso tira calor. A regra simples não conta essa parte.")
    st.markdown("O ritmo usado nessa conta veio das próprias medidas. Por isso, ela mostra se a forma da regra combina com a água de verdade.")
    st.caption("Fonte: Gieseking, 2014, um trabalho de disciplina universitária. O desenho da xícara é feito por contas e não é uma medição.")
    go("historias", "Ver as outras histórias")
    st.button("Ver de novo desde o começo", on_click=_restart, key="beb_reinicio")

def render():
    step = st.session_state.get("beb_passo", 1)
    story_step("Bebida quente", step)
    (_look, _pattern, _predict, _change, _end)[step - 1]()
