import streamlit as st
from components import charts, simulator
from components.simulator import CHART, Field, Simulation, scenario_table
from content.chemistry import DILUTION, DILUTION_VARIABLES
from models.dilution import Params, simulate
from services.dilution import PRESETS, apply, compare, explain, interpret, options
from services.formatting import decimal

ADDED, CONC = "Líquido acrescentado (mL)", "Concentração (mol/L)"

def _draw(result):
    figure = charts.lines_figure("Como a concentração muda", ADDED, CONC, [("Concentração", result.added, result.curve)])
    figure.add_scatter(x=[result.params.v2], y=[result.final], mode="markers", name="Sua mistura",
                       marker=dict(size=11, color="#F0C987"))
    st.plotly_chart(figure, key="dil_fig", **CHART)
    st.caption("A linha mostra a concentração para cada volume acrescentado. O ponto é a sua mistura.")

def _what_if(result):
    choices = options(result.params)
    kind = st.selectbox("Pergunta", list(choices), format_func=choices.get, key="dil_question")
    value = 1.0
    if kind == "c2":
        value = st.slider("Concentração do líquido acrescentado (mol/L)", 0.0, 10.0, 1.0, 0.1, key="dil_f_c2")
    elif kind == "v2":
        value = st.slider("Multiplicar o volume acrescentado por", 0.0, 3.0, 2.0, 0.1, key="dil_f_v2")
    after = simulate(apply(result.params, kind, value))
    st.markdown(f"A concentração final mudaria em **{decimal(compare(result, after), 3)} mol/L**.")
    st.plotly_chart(charts.lines_figure("Antes e depois da alteração", ADDED, CONC,
                    [("Antes", result.added, result.curve), ("Depois", after.added, after.curve)]),
                    key="dil_fig_if", **CHART)

SIM = Simulation(
    prefix="dil", area="Química", title="Concentração e diluição",
    lead="Se você põe água em um suco forte, ele fica mais fraco. Quanto? **Mude os valores e descubra.**",
    fields=(
        Field("c1", "Qual a concentração da solução do começo? (C₁, em mol/L)", 0.0, 10.0, 2.0, 0.1, 2),
        Field("v1", "Qual o volume da solução do começo? (V₁, em mL)", 1.0, 1000.0, 100.0, 1.0, 0),
        Field("c2", "Qual a concentração do líquido acrescentado? (Cₐ, em mol/L)", 0.0, 10.0, 0.0, 0.1, 2,
              help=lambda v: "Zero significa água pura." if v["c2"] == 0 else None),
        Field("v2", "Quanto líquido é acrescentado? (Vₐ, em mL)", 0.0, 2000.0, 300.0, 10.0, 0),
    ),
    params=Params, simulate=lambda p: simulate(p), presets=PRESETS, explain=explain, draw=_draw, what_if=_what_if,
    science=lambda r: st.markdown("\n".join(f"- {f.text}" for f in interpret(r))),
    series=lambda results: {"Concentração": "curve"},
    scenario_figure=lambda items, s: charts.lines_figure(
        "Comparação de cenários", ADDED, CONC, [(i.name, i.result.added, i.result.curve) for i in items]),
    measure=lambda r, s: r.final,
    table=lambda items: scenario_table(items, {
        "C₁ (mol/L)": (lambda r: r.params.c1, 2), "V₁ (mL)": (lambda r: r.params.v1, 0),
        "Cₐ (mol/L)": (lambda r: r.params.c2, 2), "Vₐ (mL)": (lambda r: r.params.v2, 0),
        "C₂ (mol/L)": (lambda r: r.final, 4), "V₂ (mL)": (lambda r: r.volume, 0)}),
    same_text="Os cenários comparados têm a mesma concentração final ({value} mol/L).",
    rank_text="A maior concentração final é a de **{high}** ({high_value} mol/L) e a menor, a de **{low}** ({low_value} mol/L).",
    sections=DILUTION, variables=DILUTION_VARIABLES,
    equations=(("Diluição, com V₂ = V₁ + Vₐ:", r"C_1V_1=C_2V_2"),
               ("Mistura de soluções do mesmo soluto:", r"C_2=\frac{C_1V_1+C_aV_a}{V_1+V_a}")),
    references=frozenset({"flowers2019"}),
)

def render():
    simulator.render(SIM)
