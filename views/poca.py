from pathlib import Path
import streamlit as st
from components.layout import chips, show_scene, story_step
from services.formatting import decimal
from services.puddle import GUESSES, MEASURED, MOMENTS, PATTERN, SALT, TOTAL, WATER, deposited, dissolved, per_liter, rows, times
from views.registry import go

SCENE = Path(__file__).parent.parent / "assets" / "poca.html"
QUARTER = WATER // 4
BEFORE, AFTER = 112, 95

def show(end, crystals=False):
    data = {"end": end, "rows": rows() if crystals else [], "total": TOTAL}
    show_scene(SCENE, data, 570)

def _move(step):
    st.session_state["poc_passo"] = step

def _answer(name, value):
    st.session_state[name] = value

def _restart():
    for name in ("poc_padrao", "poc_palpite", "poc_cristal"):
        st.session_state.pop(name, None)
    _move(1)

def _next(label, step):
    st.button(label, type="primary", on_click=_move, args=(step,), key=f"poc_{step}")

def _choices(name, values, text=str):
    for value in values:
        st.button(text(value), on_click=_answer, args=(name, value), key=f"{name}_{value}", width="stretch")

def _look():
    st.title("Olhe bem para esta poça", anchor=False)
    st.markdown("O mar encheu um buraco na pedra e foi embora. O sol seca a poça: **a água sai, mas o sal fica**. Os pontinhos brancos representam o sal.")
    show(WATER // 2)
    _next("Continuar", 2)

def _pattern():
    st.title("Descubra o padrão", anchor=False)
    st.markdown("O sal é o mesmo, mas cabe em cada vez menos água. Por isso, a água fica mais salgada.")
    answer, right = st.session_state.get("poc_padrao"), round(times(QUARTER))
    st.markdown("**Água que resta:** tudo, metade, um quarto.")
    chips(["1", "½", "¼"])
    st.markdown("**Quantas vezes mais salgada ela está. Qual número vem depois?**")
    chips(["1×", "2×", "?" if answer is None else f"{right}×"], () if answer is None else (f"{right}×",))
    if answer is None:
        _choices("poc_padrao", PATTERN, lambda v: f"{v}×")
        return
    st.markdown(f"**{'Isso mesmo!' if answer == right else f'Quase! É {right}×.'}** Se a água se divide por 4, a concentração se multiplica por 4:")
    chips([1, "÷", "¼", "=", right], (right,))
    _next("Agora, prever o futuro", 3)

def _predict():
    st.title("Use a matemática para prever", anchor=False)
    st.markdown(f"Um litro de água do mar tem cerca de **{SALT} gramas** de sal comum. Quando restar só **um quarto** da água, "
                "**quantos gramas de sal haverá em cada litro?**")
    answer, right = st.session_state.get("poc_palpite"), round(per_liter(QUARTER))
    if answer is None:
        _choices("poc_palpite", GUESSES, lambda v: f"{v} gramas por litro")
        return
    hit = "Você acertou!" if answer == right else "O sal é o mesmo, mas está em bem menos água."
    st.markdown(f"Seu palpite: **{answer} gramas por litro**. {hit}")
    show(QUARTER)
    st.markdown(f"Os **{SALT} gramas** continuam lá, agora em **{QUARTER} ml**. Basta dividir o sal pela água:")
    chips([SALT, "÷", "¼", "=", right], (right,))
    st.markdown("**Dividir o sal pela água** dá a concentração. Com essa conta, não precisamos provar a água para saber o quanto ela está salgada.")
    st.caption("Os 30 gramas por litro são um valor arredondado.")
    _next("Isso continua para sempre?", 4)

def _limit():
    st.title("Isso continua para sempre?", anchor=False)
    st.markdown("**Não.** Uma hora, a água não consegue mais manter todo o sal dissolvido, e surgem **cristais**. "
                "**Em que momento aparecem os primeiros cristais de sal comum?**")
    answer = st.session_state.get("poc_cristal")
    if answer is None:
        _choices("poc_cristal", MOMENTS)
        return
    st.markdown(f"**{'Isso mesmo!' if answer == MOMENTS[-1] else 'É bem mais tarde!'}** Os cristais só aparecem quando resta cerca de **um décimo** da água.")
    show(MEASURED[-1][0], True)
    st.markdown("Em 1849, o químico **J. Usiglio** evaporou água do mar e mediu o sal que se depositava. Para cada litro no início:")
    st.markdown(f"**Com {BEFORE} ml de água:** nenhum cristal de sal comum.")
    st.markdown(f"**Com {AFTER} ml de água:** {decimal(deposited(AFTER))} gramas de cristais.")
    st.caption("Estes números foram medidos de verdade (Usiglio, 1849, citado por Clarke, 1924). No desenho, os cristais aparecem em cada medida. "
               "Outros sais, como o gesso, se depositam antes e não foram desenhados. A velocidade da animação não é a da natureza.")
    _next("Ver a conclusão", 5)

def _end():
    st.title("O que você descobriu", anchor=False)
    st.markdown("**Na natureza:** a água evapora e o sal fica.")
    st.markdown("**Na matemática:** a concentração é o sal dividido pela água. Com metade da água, ela dobra.")
    st.markdown("**A matemática explica a natureza assim:** com uma divisão, prevemos o quanto a água fica salgada. "
                "Quando os cristais aparecem, a conta simples chega ao seu limite.")
    st.subheader("E na água do mar de verdade?", anchor=False)
    st.markdown("Use a regra com os números de Usiglio e veja até onde ela vale:")
    st.markdown(f"**Com {BEFORE} ml de água:** a conta dá **{decimal(per_liter(BEFORE, TOTAL), 0)} gramas por litro**, e nenhum cristal apareceu. Todo o sal comum continua dissolvido.")
    st.markdown(f"**Com {AFTER} ml de água:** a conta daria **{decimal(per_liter(AFTER, TOTAL), 0)} gramas por litro**. Como parte virou cristal, "
                f"ficaram dissolvidos só **{decimal(dissolved(AFTER), 0)} gramas por litro**.")
    st.markdown("**A regra simples vale enquanto o sal está todo dissolvido.** Os dados vêm de um experimento com água do mar, e não de uma poça. "
                "Na praia, a chuva e as ondas também mudam a poça. Em Race Rocks, no Canadá, uma poça de maré fica saturada de sal no verão.")
    st.caption("Fontes: Usiglio, 1849, citado por Clarke, 1924 (as medidas); Fletcher, 2004 (a poça de Race Rocks). "
               "As concentrações acima foram calculadas a partir das medidas. O desenho não é uma medição.")
    go("historias", "Ver as outras histórias")
    st.button("Ver de novo desde o começo", on_click=_restart, key="poc_reinicio")

def render():
    step = st.session_state.get("poc_passo", 1)
    story_step("Poça de mar", step)
    (_look, _pattern, _predict, _limit, _end)[step - 1]()
