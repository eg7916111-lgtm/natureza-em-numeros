import streamlit as st
from components import charts, simulator
from components.simulator import CHART, Field, Simulation, scenario_table
from content.chemistry import ARRHENIUS, ARRHENIUS_VARIABLES
from models.arrhenius import Params, simulate
from services.arrhenius import PRESETS, QUESTIONS, apply, compare, explain, interpret, times
from services.formatting import decimal

TEMP, RELATIVE = "Temperatura (K)", "Rapidez em relação à atual"

def _draw(result):
    figure = charts.lines_figure("Como a temperatura muda a rapidez", TEMP, RELATIVE,
                                 [("Rapidez", result.t, result.relative)])
    figure.add_scatter(x=[result.params.temperature], y=[1], mode="markers", name="Temperatura escolhida",
                       marker=dict(size=11, color="#F0C987"))
    st.plotly_chart(figure, key="arr_fig", **CHART)
    st.caption("O valor 1 é a rapidez na temperatura escolhida. O valor 2 significa o dobro.")

def _what_if(result):
    kind = st.selectbox("Pergunta", list(QUESTIONS), format_func=QUESTIONS.get, key="arr_question")
    if kind == "temperature":
        value = float(st.slider("Mudar a temperatura em (°C)", -30, 30, 10, 1, key="arr_f_t"))
    else:
        value = st.slider("Multiplicar a barreira por", 0.5, 1.5, 0.8, 0.05, key="arr_f_e")
    after = simulate(apply(result.params, kind, value))
    st.markdown(f"Com essa mudança, **{times(compare(result, after))}**.")
    scale = compare(result, after)
    st.plotly_chart(charts.lines_figure("Antes e depois da alteração", TEMP, RELATIVE,
                    [("Antes", result.t, result.relative), ("Depois", after.t, after.relative * scale)])
                    .update_yaxes(type="log", tickformat=None, exponentformat="power"), key="arr_fig_if", **CHART)
    st.caption("O eixo vertical é logarítmico: cada marca principal vale dez vezes a anterior.")

def _science(result):
    st.markdown("\n".join(f"- {f.text}" for f in interpret(result)))
    st.plotly_chart(charts.lines_figure("Gráfico de Arrhenius", "1000/T (1/K)", "ln k (k em 1/s)",
                    [("ln k", 1000 / result.t, result.ln_k(result.t))]), key="arr_fig_ln", **CHART)

SIM = Simulation(
    prefix="arr", area="Química", title="Temperatura e reações",
    lead="Por que a comida estraga mais devagar na geladeira? Porque o frio deixa as reações mais lentas. "
         "**Mude os valores e descubra.**",
    fields=(
        Field("temperature", "Qual a temperatura? (T, em kelvin)", 250.0, 500.0, 298.15, 1.0, 2,
              help=lambda v: f"Equivale a {decimal(v['temperature'] - 273.15, 1)} °C."),
        Field("energy", "Qual o tamanho da barreira de energia? (Ea, em kJ/mol)", 10.0, 150.0, 60.0, 1.0, 0),
        Field("log_a", "Quantas tentativas de reação por segundo? (A = 10 elevado a)", 5.0, 15.0, 11.0, 0.5, 1),
    ),
    params=Params, simulate=lambda p: simulate(p), presets=PRESETS, explain=explain,
    draw=_draw, what_if=_what_if, science=_science, series=lambda results: {"Rapidez relativa": "relative"},
    scenario_figure=lambda items, s: charts.lines_figure(
        "Comparação de cenários", TEMP, "Constante de velocidade k (1/s)",
        [(i.name, i.result.t, 10 ** (i.result.ln_k(i.result.t) / 2.302585092994046)) for i in items])
        .update_yaxes(type="log", tickformat=None, exponentformat="power"),
    measure=lambda r, s: r.constant,
    table=lambda items: scenario_table(items, {
        "T (K)": (lambda r: r.params.temperature, 2), "Ea (kJ/mol)": (lambda r: r.params.energy, 0),
        "A = 10 elevado a": (lambda r: r.params.log_a, 1), "k (1/s)": (lambda r: r.constant, 4)}),
    same_text="Os cenários comparados têm a mesma constante de velocidade ({value} 1/s).",
    rank_text="A reação mais rápida é a de **{high}** (k = {high_value} 1/s) e a mais lenta, a de **{low}** "
              "(k = {low_value} 1/s).",
    sections=ARRHENIUS, variables=ARRHENIUS_VARIABLES,
    equations=(("Equação de Arrhenius:", r"k=Ae^{-E_a/RT}"),
               ("Forma linear:", r"\ln k=\ln A-\frac{E_a}{R}\cdot\frac{1}{T}")),
    references=frozenset({"flowers2019"}),
)

def render():
    simulator.render(SIM)
