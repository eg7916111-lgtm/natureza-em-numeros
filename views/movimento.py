import streamlit as st
from components import charts, simulator
from components.simulator import CHART, Field, Simulation, scenario_table
from content.physics import MOTION, MOTION_VARIABLES
from models.motion import Params, simulate
from services.formatting import decimal
from services.motion import PRESETS, apply, compare, explain, interpret, options

TIME = "Tempo (s)"

def _draw(result):
    for key, title, unit, label, y in (
        ("s", "Onde o carrinho está", "Posição (m)", "Posição", result.s),
        ("v", "Com que velocidade ele anda", "Velocidade (m/s)", "Velocidade", result.v),
        ("a", "Quanto a velocidade muda a cada segundo", "Aceleração (m/s²)", "Aceleração", result.acc)):
        st.plotly_chart(charts.lines_figure(title, TIME, unit, [(label, result.t, y)]).update_layout(height=320),
                        key=f"mov_fig_{key}", **CHART)
    st.caption("Velocidade negativa significa que ele anda no sentido contrário.")

def _what_if(result):
    choices = options(result.params)
    if not choices:
        st.markdown("O carrinho está parado. Dê a ele uma velocidade ou uma aceleração para fazer perguntas.")
        return
    kind = st.selectbox("Pergunta", list(choices), format_func=choices.get, key="mov_question")
    factor = st.slider("Multiplicar o ritmo atual por", 0.5, 1.5, 1.25, 0.05, key="mov_factor") if kind == "a" else 1.0
    after = simulate(apply(result.params, kind, factor))
    st.markdown(f"A posição final mudaria em **{decimal(compare(result, after), 2)} m**.")
    st.plotly_chart(charts.lines_figure("Antes e depois da alteração", TIME, "Posição (m)",
                                        [("Antes", result.t, result.s), ("Depois", after.t, after.s)]),
                    key="mov_fig_if", **CHART)

SIM = Simulation(
    prefix="mov", area="Física", title="Movimento dos corpos",
    lead="Um carrinho anda em linha reta. Onde ele estará daqui a alguns segundos? **Mude os valores e descubra.**",
    fields=(
        Field("s0", "Onde o carrinho começa? (s₀, em metros)", -100.0, 100.0, 0.0, 1.0, 0),
        Field("v0", "Qual a velocidade no começo? (v₀, em m/s)", -50.0, 50.0, 10.0, 1.0, 0),
        Field("a", "Quanto a velocidade muda a cada segundo? (a, em m/s²)", -10.0, 10.0, -2.0, 0.5, 1),
        Field("duration", "Por quantos segundos? (T)", 1.0, 60.0, 12.0, 1.0, 0),
    ),
    params=Params, simulate=lambda p: simulate(p), presets=PRESETS, explain=explain, draw=_draw, what_if=_what_if,
    science=lambda r: st.markdown("\n".join(f"- {f.text}" for f in interpret(r))),
    series=lambda results: {"Posição": "s"},
    scenario_figure=lambda items, s: charts.lines_figure(
        "Comparação de cenários", TIME, "Posição (m)", [(i.name, i.result.t, i.result.s) for i in items]),
    measure=lambda r, s: float(r.s[-1]),
    table=lambda items: scenario_table(items, {
        "s₀ (m)": (lambda r: r.params.s0, 0), "v₀ (m/s)": (lambda r: r.params.v0, 0), "a (m/s²)": (lambda r: r.params.a, 1),
        "T (s)": (lambda r: r.params.duration, 0), "Posição final (m)": (lambda r: float(r.s[-1]), 2),
        "Distância (m)": (lambda r: r.distance, 2)}),
    same_text="Os cenários comparados terminam na mesma posição ({value} m).",
    rank_text="A maior posição final é a de **{high}** ({high_value} m) e a menor, a de **{low}** ({low_value} m).",
    sections=MOTION, variables=MOTION_VARIABLES,
    equations=(("Movimento uniforme, com velocidade constante:", r"s(t)=s_0+vt"),
               ("Movimento uniformemente variado, com aceleração constante:",
                r"s(t)=s_0+v_0t+\frac{at^2}{2} \qquad v(t)=v_0+at")),
    references=frozenset({"moebs2016"}),
)

def render():
    simulator.render(SIM)
