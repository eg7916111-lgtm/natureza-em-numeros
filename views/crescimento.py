import streamlit as st
from components import charts, simulator
from components.simulator import CHART, Field, Simulation, scenario_table
from content.population import SECTIONS, VARIABLES
from models.population import Params, simulate
from services.formatting import fmt
from services.interpretation import interpret
from services.plain import PRESETS, explain, rate_help
from services.scales import linear_limits
from services.what_if import apply, compare, options

MODELS = {"Comida limitada": "log", "Comida sem fim": "exp"}

def _series(results):
    return {n: k for n, k in MODELS.items() if k == "exp" or any(r.log_n is not None for r in results)}

def _draw(result):
    mode = st.session_state.get("pop_mode", "Ajustada")
    st.plotly_chart(charts.population_figure(result, mode), key="pop_fig_n", **CHART)
    legend = []
    if result.log_n is not None:
        legend.append("Linha cheia: com comida limitada. Linha tracejada: se a comida nunca acabasse.")
    if mode == "Ajustada" and linear_limits(result).n_clipped:
        legend.append("A linha tracejada sobe tanto que sai do quadro.")
    st.caption(" ".join(legend + ["Cada ponto da linha mostra quantos animais há naquele dia."]))

def _what_if(result):
    choices = options(result.params)
    kind = st.selectbox("Pergunta", list(choices), format_func=choices.get, key="pop_question")
    factor = st.slider("Multiplicar o ritmo atual por", 0.5, 1.5, 1.25, 0.05) if kind == "r" else 1.0
    after = simulate(apply(result.params, kind, factor))
    names = _series([result])
    model = names[st.radio("Situação", list(names), horizontal=True, key="pop_if_model")]
    difference, percent = compare(result, after, model)
    st.markdown(f"Depois de {fmt(result.params.duration, 0)} dias, a diferença seria de **{fmt(difference)} "
                f"indivíduos** ({fmt(percent)}%).")
    st.plotly_chart(charts.what_if_figure(result, after, model), key="pop_fig_if", **CHART)

def _science(result):
    p = result.params
    st.caption(f"Valores utilizados: N₀ = {fmt(p.n0, 0)}, r = {fmt(p.r)} por dia, "
               f"K = {fmt(p.k, 0)}, T = {fmt(p.duration, 0)} dias.")
    if result.log_n is None:
        st.info("Com r < 0, o modelo logístico foi omitido: nessa condição, sua equação não representa "
                "declínio limitado por recursos.")
    st.markdown("\n".join(f"- {f.text}" for f in interpret(result)))
    mode = st.radio("Escala dos gráficos", ["Ajustada", "Completa", "Logarítmica"], horizontal=True, key="pop_mode")
    if mode != "Completa" and linear_limits(result).rate_clipped:
        st.caption("A curva exponencial ultrapassa a área exibida de dN/dt.")
    st.plotly_chart(charts.rate_figure(result, mode), key="pop_fig_rate", **CHART)

def _values(result, series):
    return result.exp_n if series == "exp" else result.log_n

def _measure(result, series):
    values = _values(result, series)
    return None if values is None else float(values[-1])

SIM = Simulation(
    prefix="pop", area="Biologia", title="Crescimento populacional",
    lead="Imagine 50 coelhos em um campo. Quantos haverá daqui a um mês? "
         "Depende de haver comida para todos. **Mude os valores e descubra.**",
    fields=(
        Field("n0", "Quantos animais há no começo? (N₀)", 1.0, 10000.0, 50.0, 1.0, 0),
        Field("r", "Com que rapidez se multiplicam? (r, por dia)", -0.5, 1.0, 0.2, 0.01, 2,
              help=lambda v: rate_help(v["r"])),
        Field("k", "Quantos animais o ambiente sustenta? (K)", 10.0, 20000.0, 1000.0, 10.0, 0),
        Field("duration", "Por quantos dias? (T)", 1.0, 100.0, 30.0, 1.0, 0),
    ),
    params=Params, simulate=lambda p: simulate(p), presets=PRESETS, explain=explain,
    draw=_draw, what_if=_what_if, science=_science, series=_series,
    scenario_figure=lambda items, s: charts.scenario_figure([i for i in items if _values(i.result, s) is not None], s),
    measure=_measure,
    table=lambda items: scenario_table(items, {
        "N₀": (lambda r: r.params.n0, 0), "r (1/dia)": (lambda r: r.params.r, 2), "K": (lambda r: r.params.k, 0),
        "T (dias)": (lambda r: r.params.duration, 0), "N(T) exponencial": (lambda r: _measure(r, "exp"), 2),
        "N(T) logístico": (lambda r: _measure(r, "log"), 2)}),
    same_text="Os cenários comparados chegam à mesma população final ({value}).",
    rank_text="Ao final de cada simulação, a maior população é a de **{high}** ({high_value}) "
              "e a menor, a de **{low}** ({low_value}).",
    sections=SECTIONS, variables=VARIABLES,
    equations=(
        ("Crescimento exponencial, com comida sem fim:", r"\frac{dN}{dt}=rN \qquad N(t)=N_0e^{rt}"),
        ("Crescimento logístico, com comida limitada:", r"\frac{dN}{dt}=rN\left(1-\frac{N}{K}\right)"),
        ("Solução do modelo logístico:", r"N(t)=\frac{K}{1+\left(\frac{K-N_0}{N_0}\right)e^{-rt}}"),
    ),
    references=frozenset({"bacaer2011", "malthus1798", "murray2002"}),
)

def render():
    simulator.render(SIM)
