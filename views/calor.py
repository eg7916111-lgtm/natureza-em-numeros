import numpy as np
import streamlit as st
from components import charts, simulator
from components.simulator import CHART, Field, Simulation, scenario_table
from content.physics import HEAT, HEAT_VARIABLES
from models.heat import Params, simulate
from services.formatting import decimal
from services.heat import PRESETS, QUESTIONS, apply, compare, explain, interpret

TIME, TEMP = "Tempo (min)", "Temperatura (°C)"

def _draw(result):
    st.plotly_chart(charts.lines_figure(
        "Como a temperatura muda", TIME, TEMP,
        [("Objeto", result.t, result.temp), ("Ambiente", result.t, np.full(len(result.t), result.params.ta))]),
        key="heat_fig", **CHART)
    st.caption("Linha cheia: o objeto. Linha tracejada: o ambiente.")

def _what_if(result):
    kind = st.selectbox("Pergunta", list(QUESTIONS), format_func=QUESTIONS.get, key="heat_question")
    if kind == "k":
        value = st.slider("Multiplicar o ritmo atual por", 0.5, 2.0, 1.5, 0.05, key="heat_f_k")
    else:
        value = float(st.slider("Mudar a temperatura em (°C)", -20, 20, 10, 1, key=f"heat_f_{kind}"))
    after = simulate(apply(result.params, kind, value))
    st.markdown(f"A temperatura final mudaria em **{decimal(compare(result, after), 1)} °C**.")
    st.plotly_chart(charts.lines_figure("Antes e depois da alteração", TIME, TEMP,
                                        [("Antes", result.t, result.temp), ("Depois", after.t, after.temp)]),
                    key="heat_fig_if", **CHART)

def _science(result):
    st.markdown("\n".join(f"- {f.text}" for f in interpret(result)))
    st.plotly_chart(charts.lines_figure("Taxa de variação da temperatura", TIME, "dT/dt (°C/min)",
                                        [("dT/dt", result.t, result.rate)]), key="heat_fig_rate", **CHART)

SIM = Simulation(
    prefix="heat", area="Física", title="Transferência de calor",
    lead="Um café quente esfria rápido no começo e devagar depois. **Mude os valores e descubra.**",
    fields=(
        Field("t0", "Qual a temperatura no começo? (T₀, em °C)", -20.0, 200.0, 90.0, 1.0, 0),
        Field("ta", "Qual a temperatura do ambiente? (Tₐ, em °C)", -20.0, 60.0, 25.0, 1.0, 0),
        Field("k", "Com que rapidez ele troca calor? (k, por minuto)", 0.005, 0.5, 0.05, 0.005, 3),
        Field("duration", "Por quantos minutos? (t)", 1.0, 240.0, 60.0, 1.0, 0),
    ),
    params=Params, simulate=lambda p: simulate(p), presets=PRESETS, explain=explain,
    draw=_draw, what_if=_what_if, science=_science,
    series=lambda results: {"Temperatura": "temp"},
    scenario_figure=lambda items, s: charts.lines_figure(
        "Comparação de cenários", TIME, TEMP, [(i.name, i.result.t, i.result.temp) for i in items]),
    measure=lambda r, s: r.final,
    table=lambda items: scenario_table(items, {
        "T₀ (°C)": (lambda r: r.params.t0, 0), "Tₐ (°C)": (lambda r: r.params.ta, 0), "k (1/min)": (lambda r: r.params.k, 3),
        "t (min)": (lambda r: r.params.duration, 0), "Temperatura final (°C)": (lambda r: r.final, 2)}),
    same_text="Os cenários comparados terminam na mesma temperatura ({value} °C).",
    rank_text="A maior temperatura final é a de **{high}** ({high_value} °C) e a menor, a de **{low}** ({low_value} °C).",
    sections=HEAT, variables=HEAT_VARIABLES,
    equations=(("Lei de resfriamento de Newton:", r"\frac{dT}{dt}=-k(T-T_a)"),
               ("Solução:", r"T(t)=T_a+(T_0-T_a)e^{-kt}")),
    references=frozenset({"vollmer2009"}),
)

def render():
    simulator.render(SIM)
