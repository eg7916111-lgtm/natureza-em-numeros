import streamlit as st
from components import charts, simulator
from components.simulator import CHART, Field, Simulation, scenario_table
from content.mathematics import FRACTALS, FRACTALS_VARIABLES
from models.fractals import JULIA, MANDELBROT, SIERPINSKI, Params, simulate
from services.formatting import decimal
from services.fractals import PRESETS, apply, compare, explain, interpret, options

NAMES = {MANDELBROT: "Conjunto de Mandelbrot", JULIA: "Conjunto de Julia", SIERPINSKI: "Triângulo de Sierpinski"}
cached = st.cache_data(max_entries=32, show_spinner=False)(lambda p: simulate(p))

def _figure(result, title):
    if result.triangles is not None:
        return charts.triangles_figure(result.triangles, title)
    return charts.escape_figure(result, title)

def _draw(result):
    st.plotly_chart(_figure(result, NAMES[int(result.params.kind)]), key="fra_fig", **CHART)

def _what_if(result):
    choices = options(result.params)
    kind = st.selectbox("Pergunta", list(choices), format_func=choices.get, key="fra_question")
    if kind == "depth":
        value = st.slider("Quantos recortes?", 0, 8, 2, 1, key="fra_f_depth")
    elif kind == "iterations":
        value = st.slider("Quantas repetições?", 1, 300, 15, 1, key="fra_f_iterations")
    else:
        value = st.slider("Somar ao primeiro número", -0.2, 0.2, 0.05, 0.01, key="fra_f_cr")
    after = cached(apply(result.params, kind, value))
    st.markdown(f"A parte que resta mudaria em **{decimal(compare(result, after), 2)} pontos percentuais**.")
    left, right = st.columns(2)
    with left:
        st.plotly_chart(_figure(result, "Antes"), key="fra_fig_a", **CHART)
    with right:
        st.plotly_chart(_figure(after, "Depois"), key="fra_fig_b", **CHART)

def _integer(key):
    return lambda v: None if v[key] == int(v[key]) else "Informe um número inteiro."

SIM = Simulation(
    prefix="fra", area="Matemática", title="Geometria fractal",
    lead="Uma regra simples, repetida muitas vezes, pode criar figuras cheias de detalhes. **Mude os valores e descubra.**",
    fields=(
        Field("kind", "Qual figura?", 0.0, 2.0, 0.0, 1.0, 0, options=tuple(NAMES.items())),
        Field("iterations", "Quantas vezes repetir a regra?", 1.0, 300.0, 80.0, 1.0, 0, check=_integer("iterations"),
              help=lambda v: "Não muda o triângulo de Sierpinski." if v["kind"] == SIERPINSKI else None),
        Field("zoom", "Quantas vezes ampliar?", 1.0, 500.0, 1.0, 1.0, 0,
              help=lambda v: "Não muda o triângulo de Sierpinski." if v["kind"] == SIERPINSKI else None),
        Field("cr", "Primeiro número da regra de Julia (parte real de c)", -2.0, 2.0, -0.8, 0.01, 3,
              help=lambda v: None if v["kind"] == JULIA else "Só muda o conjunto de Julia."),
        Field("ci", "Segundo número da regra de Julia (parte imaginária de c)", -2.0, 2.0, 0.156, 0.01, 3,
              help=lambda v: None if v["kind"] == JULIA else "Só muda o conjunto de Julia."),
        Field("depth", "Quantos recortes no triângulo?", 0.0, 8.0, 5.0, 1.0, 0, check=_integer("depth"),
              help=lambda v: None if v["kind"] == SIERPINSKI else "Só muda o triângulo de Sierpinski."),
    ),
    params=Params, simulate=lambda p: cached(p), presets=PRESETS, explain=explain, draw=_draw, what_if=_what_if,
    science=lambda r: st.markdown("\n".join(f"- {f.text}" for f in interpret(r))),
    series=lambda results: {"Parte que resta (%)": "kept"},
    scenario_figure=lambda items, s: charts.bars_figure("Comparação de cenários", "Parte que resta (%)",
                                                        [(i.name, i.result.kept) for i in items]),
    measure=lambda r, s: r.kept,
    table=lambda items: scenario_table(items, {
        "Repetições": (lambda r: r.params.iterations, 0), "Ampliação": (lambda r: r.params.zoom, 0),
        "c real": (lambda r: r.params.cr, 3), "c imaginário": (lambda r: r.params.ci, 3),
        "Recortes": (lambda r: r.params.depth, 0), "Parte que resta (%)": (lambda r: r.kept, 2)}),
    same_text="Nos cenários comparados, resta a mesma parte ({value}%).",
    rank_text="A maior parte que resta é a de **{high}** ({high_value}%) e a menor, a de **{low}** ({low_value}%).",
    sections=FRACTALS, variables=FRACTALS_VARIABLES,
    equations=(("Regra de Mandelbrot e Julia:", r"z_{n+1}=z_n^2+c"),
               ("Dimensão do triângulo de Sierpinski:", r"D=\frac{\ln 3}{\ln 2}\approx 1{,}585")),
    references=frozenset({"falconer2003"}),
)

def render():
    simulator.render(SIM)
