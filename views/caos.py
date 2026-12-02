import streamlit as st
from components import charts, simulator
from components.simulator import CHART, Field, Simulation, scenario_table
from content.mathematics import CHAOS, CHAOS_VARIABLES
from models.chaos import Params, bifurcation, simulate
from services.chaos import PRESETS, QUESTIONS, apply, compare, explain, interpret
from services.formatting import decimal

STEP, VALUE = "Passo", "Valor x"
cached_bifurcation = st.cache_data(show_spinner=False)(lambda: bifurcation())

def _draw(result):
    st.plotly_chart(charts.lines_figure("Como o valor muda a cada passo", STEP, VALUE,
                    [("Seu começo", result.n, result.x), ("Começo quase igual", result.n, result.near)])
                    .update_yaxes(tickformat=",.1f"), key="cha_fig", **CHART)
    st.caption("Linha cheia: o começo que você escolheu. Linha tracejada: um começo 0,00001 diferente.")
    st.plotly_chart(charts.bifurcation_figure(*cached_bifurcation(), result.params.r), key="cha_fig_bif", **CHART)
    st.caption("Para cada ritmo r, o desenho mostra os valores visitados depois de muito tempo. Uma linha: estável. Duas "
               "ou mais: ciclo. Uma mancha: caos. O traço vertical é o seu r, quando ele está entre 2,5 e 4.")

def _what_if(result):
    kind = st.selectbox("Pergunta", list(QUESTIONS), format_func=QUESTIONS.get, key="cha_question")
    if kind == "r":
        value = st.slider("Somar ao ritmo r", -0.2, 0.2, 0.05, 0.01, key="cha_f_r")
    else:
        value = st.slider("Somar ao começo", -0.01, 0.01, 0.001, 0.0005, format="%.4f", key="cha_f_x0")
    after = simulate(apply(result.params, kind, value))
    st.markdown(f"A maior diferença entre as duas sequências seria de **{decimal(compare(result, after), 3)}**.")
    st.plotly_chart(charts.lines_figure("Antes e depois da alteração", STEP, VALUE,
                    [("Antes", result.n, result.x), ("Depois", after.n, after.x)]).update_yaxes(tickformat=",.1f"),
                    key="cha_fig_if", **CHART)

SIM = Simulation(
    prefix="cha", area="Matemática", title="Teoria do caos",
    lead="Uma conta simples, repetida várias vezes, pode dar um resultado quase impossível de prever. "
         "**Mude os valores e descubra.**",
    fields=(
        Field("r", "Qual o ritmo de reprodução? (r)", 0.0, 4.0, 3.9, 0.01, 2),
        Field("x0", "Qual o valor no começo? (x₀)", 0.01, 0.99, 0.2, 0.01, 2),
        Field("steps", "Quantos passos? (n)", 10.0, 200.0, 60.0, 1.0, 0,
              check=lambda v: None if v["steps"] == int(v["steps"]) else "Informe um número inteiro."),
    ),
    params=Params, simulate=lambda p: simulate(p), presets=PRESETS, explain=explain, draw=_draw, what_if=_what_if,
    science=lambda r: st.markdown("\n".join(f"- {f.text}" for f in interpret(r))),
    series=lambda results: {"Valor x": "x"},
    scenario_figure=lambda items, s: charts.lines_figure(
        "Comparação de cenários", STEP, VALUE, [(i.name, i.result.n, i.result.x) for i in items])
        .update_yaxes(tickformat=",.1f"),
    measure=lambda r, s: float(r.x[-1]),
    table=lambda items: scenario_table(items, {
        "r": (lambda r: r.params.r, 2), "x₀": (lambda r: r.params.x0, 2), "Passos": (lambda r: r.params.steps, 0),
        "Último valor": (lambda r: float(r.x[-1]), 4), "Período": (lambda r: r.period, 0)}),
    same_text="Os cenários comparados terminam no mesmo valor ({value}).",
    rank_text="O maior último valor é o de **{high}** ({high_value}) e o menor, o de **{low}** ({low_value}).",
    sections=CHAOS, variables=CHAOS_VARIABLES,
    equations=(("Mapa logístico:", r"x_{n+1}=r\,x_n(1-x_n)"),
               ("Expoente de Lyapunov:", r"\lambda=\lim_{N\to\infty}\frac{1}{N}\sum_{n=0}^{N-1}\ln|r(1-2x_n)|")),
    references=frozenset({"may1976"}),
)

def render():
    simulator.render(SIM)
