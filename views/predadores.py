import streamlit as st
from components import charts, simulator
from components.simulator import CHART, Field, Simulation, scenario_table
from content.predator_prey import SECTIONS, VARIABLES
from models.predator_prey import Params, simulate
from services.formatting import fmt
from services.predator_prey import PRESETS, QUESTIONS, apply, compare, explain, interpret

NAMES = {"Coelhos": "x", "Raposas": "y"}

def _draw(result):
    st.plotly_chart(charts.lines_figure(
        "Quantos animais há a cada ano", "Tempo (anos)", "Número de animais",
        [("Coelhos", result.t, result.x), ("Raposas", result.t, result.y)]), key="lv_fig_t", **CHART)
    st.caption("Linha cheia: coelhos. Linha tracejada: raposas.")

def _what_if(result):
    kind = st.selectbox("Pergunta", list(QUESTIONS), format_func=QUESTIONS.get, key="lv_question")
    factor = 1.25
    if kind not in ("x0", "y0"):
        factor = st.slider("Multiplicar o ritmo atual por", 0.5, 1.5, 1.25, 0.05, key="lv_factor")
    after = simulate(apply(result.params, kind, factor))
    name = st.radio("Grupo", list(NAMES), horizontal=True, key="lv_if_series")
    series = NAMES[name]
    difference, percent = compare(result, after, series)
    st.markdown(f"O maior número de {name.lower()} no período mudaria em **{fmt(difference)}** ({fmt(percent)}%).")
    st.plotly_chart(charts.lines_figure(
        "Antes e depois da alteração", "Tempo (anos)", "Número de animais",
        [("Antes", result.t, getattr(result, series)), ("Depois", after.t, getattr(after, series))]),
        key="lv_fig_if", **CHART)

def _science(result):
    st.markdown("\n".join(f"- {f.text}" for f in interpret(result)))
    st.plotly_chart(charts.phase_figure([("Trajetória", result)]), key="lv_fig_phase", **CHART)

def _scenario_figure(items, series):
    if series == "phase":
        return charts.phase_figure([(i.name, i.result) for i in items])
    return charts.lines_figure("Comparação de cenários", "Tempo (anos)", "Número de animais",
                               [(i.name, i.result.t, getattr(i.result, series)) for i in items])

SIM = Simulation(
    prefix="lv", area="Biologia", title="Predadores e presas",
    lead="Mais coelhos alimentam mais raposas. Mais raposas reduzem os coelhos. E o ciclo recomeça. "
         "**Mude os valores e descubra.**",
    fields=(
        Field("x0", "Quantos coelhos há no começo? (x₀)", 1.0, 200.0, 10.0, 1.0, 0),
        Field("y0", "Quantas raposas há no começo? (y₀)", 1.0, 200.0, 5.0, 1.0, 0),
        Field("alpha", "Com que rapidez os coelhos se multiplicam? (α, por ano)", 0.1, 2.0, 1.0, 0.05, 2),
        Field("beta", "Com que facilidade as raposas caçam? (β, por raposa e ano)", 0.01, 0.2, 0.1, 0.01, 2),
        Field("delta", "Quanto a caça ajuda as raposas a se multiplicar? (δ, por coelho e ano)",
              0.01, 0.2, 0.075, 0.005, 3),
        Field("gamma", "Com que rapidez as raposas morrem? (γ, por ano)", 0.1, 2.0, 1.5, 0.05, 2),
        Field("duration", "Por quantos anos? (T)", 1.0, 100.0, 30.0, 1.0, 0),
    ),
    params=Params, simulate=lambda p: simulate(p), presets=PRESETS, explain=explain,
    draw=_draw, what_if=_what_if, science=_science,
    series=lambda results: {**NAMES, "Coelhos e raposas juntos": "phase"},
    scenario_figure=_scenario_figure,
    measure=lambda r, s: None if s == "phase" else float(getattr(r, s).max()),
    table=lambda items: scenario_table(items, {
        "x₀": (lambda r: r.params.x0, 0), "y₀": (lambda r: r.params.y0, 0), "α": (lambda r: r.params.alpha, 2),
        "β": (lambda r: r.params.beta, 2), "δ": (lambda r: r.params.delta, 3), "γ": (lambda r: r.params.gamma, 2),
        "T (anos)": (lambda r: r.params.duration, 0), "Máx. coelhos": (lambda r: float(r.x.max()), 2),
        "Máx. raposas": (lambda r: float(r.y.max()), 2)}),
    same_text="Os cenários comparados têm o mesmo valor máximo ({value}).",
    rank_text="No período simulado, o maior valor máximo é o de **{high}** ({high_value}) "
              "e o menor, o de **{low}** ({low_value}).",
    sections=SECTIONS, variables=VARIABLES,
    equations=(("Presas:", r"\frac{dx}{dt}=\alpha x-\beta xy"), ("Predadores:", r"\frac{dy}{dt}=\delta xy-\gamma y")),
    references=frozenset({"lotka1920", "volterra1926", "murray2002"}),
)

def render():
    simulator.render(SIM)
