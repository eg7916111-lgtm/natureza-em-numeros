import streamlit as st
from components import charts, simulator
from components.simulator import CHART, Field, Simulation, scenario_table
from content.chemistry import KINETICS, KINETICS_VARIABLES
from models.kinetics import Params, simulate
from services.formatting import decimal
from services.kinetics import PRESETS, QUESTIONS, apply, compare, explain, interpret

TIME, CONC = "Tempo (min)", "Concentração (mol/L)"

def _draw(result):
    st.plotly_chart(charts.lines_figure("Quanto há de cada substância", TIME, CONC,
                    [("Substância que reage", result.t, result.a), ("Substância formada", result.t, result.b)]),
                    key="kin_fig", **CHART)
    st.caption("Linha cheia: o que ainda não reagiu. Linha tracejada: o que se formou.")

def _what_if(result):
    kind = st.selectbox("Pergunta", list(QUESTIONS), format_func=QUESTIONS.get, key="kin_question")
    value = 1.0
    if kind == "k":
        value = st.slider("Multiplicar o ritmo atual por", 0.5, 2.0, 1.5, 0.05, key="kin_f_k")
    elif kind == "temperature":
        value = float(st.slider("Mudar a temperatura em (°C)", -20, 40, 10, 1, key="kin_f_t"))
        st.caption("Exemplo com energia de ativação de 50 kJ/mol, a partir de 25 °C.")
    after = simulate(apply(result.params, kind, value))
    st.markdown(f"A concentração final da substância que reage mudaria em **{decimal(compare(result, after), 4)} mol/L**.")
    st.plotly_chart(charts.lines_figure("Antes e depois da alteração", TIME, CONC,
                    [("Antes", result.t, result.a), ("Depois", after.t, after.a)]), key="kin_fig_if", **CHART)

def _science(result):
    st.markdown("\n".join(f"- {f.text}" for f in interpret(result)))
    st.plotly_chart(charts.lines_figure("Velocidade da reação", TIME, "k[A] (mol/(L·min))",
                                        [("Velocidade", result.t, result.rate)]), key="kin_fig_rate", **CHART)

SIM = Simulation(
    prefix="kin", area="Química", title="Velocidade das reações",
    lead="Uma substância se transforma em outra. Quanto tempo isso leva? **Mude os valores e descubra.**",
    fields=(
        Field("a0", "Quanto há da substância no começo? ([A]₀, em mol/L)", 0.01, 5.0, 1.0, 0.01, 2),
        Field("k", "Com que rapidez ela reage? (k, por minuto)", 0.001, 1.0, 0.05, 0.001, 3),
        Field("duration", "Por quantos minutos? (t)", 1.0, 240.0, 60.0, 1.0, 0),
    ),
    params=Params, simulate=lambda p: simulate(p), presets=PRESETS, explain=explain,
    draw=_draw, what_if=_what_if, science=_science, series=lambda results: {"Substância que reage": "a"},
    scenario_figure=lambda items, s: charts.lines_figure(
        "Comparação de cenários", TIME, CONC, [(i.name, i.result.t, i.result.a) for i in items]),
    measure=lambda r, s: float(r.a[-1]),
    table=lambda items: scenario_table(items, {
        "[A]₀ (mol/L)": (lambda r: r.params.a0, 2), "k (1/min)": (lambda r: r.params.k, 3),
        "t (min)": (lambda r: r.params.duration, 0), "[A] final (mol/L)": (lambda r: float(r.a[-1]), 4),
        "Transformado (%)": (lambda r: r.converted, 2)}),
    same_text="Os cenários comparados terminam com a mesma concentração ({value} mol/L).",
    rank_text="A maior concentração final é a de **{high}** ({high_value} mol/L) e a menor, a de **{low}** ({low_value} mol/L).",
    sections=KINETICS, variables=KINETICS_VARIABLES,
    equations=(("Lei de velocidade:", r"-\frac{d[A]}{dt}=k[A]"), ("Solução:", r"[A](t)=[A]_0e^{-kt}")),
    references=frozenset({"flowers2019"}),
)

def render():
    simulator.render(SIM)
