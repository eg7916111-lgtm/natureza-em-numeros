from pathlib import Path
import streamlit as st
from components.layout import chips, show_scene, story_step
from services.sunflower import ANGLES, COUNTED, FIBONACCI, SEQUENCE, SPIRALS, next_options, scene
from views.registry import go

SCENE = Path(__file__).parent.parent / "assets" / "girassol.html"
A, B = SPIRALS.values()
RESULTS = ("As sementes formam 3 filas e sobra quase todo o espaço.",
           "Mudou só um pouquinho e já aparecem braços, com buracos entre eles.",
           "Agora as sementes se espalham por igual, quase sem buracos.")

def show(**options):
    data = scene(**options)
    show_scene(SCENE, data, 585 if options.get("spirals") or options.get("bar") else 505)

def _move(step):
    st.session_state["fib_passo"] = step

def _answer(value):
    st.session_state["fib_resposta"] = value

def _restart():
    st.session_state.pop("fib_resposta", None)
    _move(1)

def _next(label, step):
    st.button(label, type="primary", on_click=_move, args=(step,), key=f"fib_{step}")

def _look():
    st.title("Olhe bem para este girassol", anchor=False)
    st.markdown("As sementes do miolo formam **espirais**. Será que é por acaso?")
    show()
    _next("Continuar", 2)

def _pattern():
    st.title("Descubra o padrão", anchor=False)
    st.markdown("Guarde estes números, porque eles vão aparecer na flor. **Qual vem depois?**")
    answer, right = st.session_state.get("fib_resposta"), next_options()[1]
    chips(SEQUENCE[:6] + (["?"] if answer is None else [right]), () if answer is None else (right,))
    if answer is None:
        for value in next_options():
            st.button(str(value), on_click=_answer, args=(value,), key=f"opcao_{value}", width="stretch")
        return
    st.markdown(f"**{'Isso mesmo!' if answer == right else f'Quase! É o {right}.'}** É só somar os dois últimos:")
    chips(["5", "+", "8", "=", right], (right,))
    st.markdown("Essa é a **sequência de Fibonacci**: cada número é a soma dos dois anteriores. Continuando:")
    chips(SEQUENCE)
    _next("Agora, procurar na flor", 3)

def _count():
    st.title("Agora conte as espirais", anchor=False)
    st.markdown("As espirais giram para os dois lados. Escolha um e acompanhe a contagem.")
    side = st.radio("Contar", list(SPIRALS), key="fib_lado", horizontal=True, label_visibility="collapsed")
    show(spirals=SPIRALS[side])
    st.markdown(f"São **{A}** para um lado e **{B}** para o outro. Os dois são números de Fibonacci, e **um vem logo depois do outro**:")
    chips(SEQUENCE, (A, B))
    _next("Por que esses números?", 4)

def _angle():
    st.title("Por que esses números?", anchor=False)
    st.markdown("Neste desenho, cada semente fica girada em relação à anterior, sempre o mesmo tanto. **Mude o giro** e veja o que acontece com a flor.")
    choice = st.radio("Giro", list(ANGLES), key="fib_giro", label_visibility="collapsed")
    show(angle=ANGLES[choice], bar=True)
    st.markdown(f"**{RESULTS[list(ANGLES).index(choice)]}**")
    st.markdown("Esse giro especial está ligado a Fibonacci: divida a volta inteira em **34** partes e ande **13**. "
                f"Dá {360 * 13 / 34:.1f}°".replace(".", ",") + ", quase o giro da flor. E **13** e **34** são números de Fibonacci.")
    _next("Ver a conclusão", 5)

def _end():
    st.title("O que você descobriu", anchor=False)
    st.markdown("**Na natureza:** as sementes do girassol formam espirais para os dois lados.")
    st.markdown("**Na matemática:** a sequência de Fibonacci e um giro que se repete descrevem esse desenho.")
    st.markdown("**A matemática explica a natureza assim:** ela encontra a regra por trás do que vemos e usa essa regra para prever.")
    st.subheader("E nos girassóis de verdade?", anchor=False)
    st.markdown(f"O girassol daqui é um desenho feito por contas. Em uma pesquisa com a ajuda do público, foram contadas espirais de girassóis reais: "
                f"de **{COUNTED} contagens, {FIBONACCI} deram números de Fibonacci**. São quase 3 em cada 4.")
    st.html(f'<div class="bar" role="img" aria-label="{FIBONACCI} de {COUNTED} contagens"><i style="width:{100 * FIBONACCI / COUNTED:.1f}%"></i></div>')
    st.markdown("**Nem sempre acontece.** As outras contagens deram números diferentes. A regra aparece muito, mas a natureza tem variações. "
                "E nem tudo o que dizem que tem Fibonacci realmente tem.")
    st.caption("Dados: Swinton e Ochu, 2016. Os cientistas ainda estudam como a planta forma esse padrão.")
    go("historias", "Ver as outras histórias")
    st.button("Ver de novo desde o começo", on_click=_restart, key="fib_reinicio")

def render():
    step = st.session_state.get("fib_passo", 1)
    story_step("Fibonacci no girassol", step)
    (_look, _pattern, _count, _angle, _end)[step - 1]()
