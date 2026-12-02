import streamlit as st
from components import charts, simulator
from components.simulator import CHART, Field, Simulation, scenario_table
from content.sir import NOTICE, SECTIONS, VARIABLES
from models.sir import Params, simulate
from services.formatting import fmt
from services.sir import PRESETS, apply, compare, explain, interpret, options, rate_help

def _draw(result):
    st.plotly_chart(charts.lines_figure(
        "Quantas pessoas há em cada grupo", "Tempo (dias)", "Número de pessoas",
        [("Podem pegar", result.t, result.s), ("Doentes", result.t, result.i), ("Recuperados", result.t, result.r)]),
        key="sir_fig_t", **CHART)
    st.caption("Linha cheia: quem pode pegar a doença. Tracejada: doentes. Pontilhada: recuperados.")

def _what_if(result):
    choices = options(result.params)
    kind = st.selectbox("Pergunta", list(choices), format_func=choices.get, key="sir_question")
    if kind == "beta":
        value = st.slider("Multiplicar a facilidade de transmissão por", 0.25, 2.0, 0.5, 0.05, key="sir_f_beta")
    elif kind == "infection":
        value = st.slider("Multiplicar o tempo de doença por", 0.5, 1.5, 0.75, 0.05, key="sir_f_infection")
    else:
        value = st.slider("Parte das pessoas que passa a ser imune (%)", 0, 90, 50, 5, key="sir_f_immune") / 100
    after = simulate(apply(result.params, kind, value))
    difference, percent = compare(result, after)
    st.markdown(f"O maior número de doentes ao mesmo tempo mudaria em **{fmt(difference)} pessoas** ({fmt(percent)}%).")
    st.plotly_chart(charts.lines_figure(
        "Doentes, antes e depois da alteração", "Tempo (dias)", "Número de pessoas",
        [("Antes", result.t, result.i), ("Depois", after.t, after.i)]), key="sir_fig_if", **CHART)

def _science(result):
    st.markdown("**R(0)** é o número de recuperados no início. **ℛ₀** é o número básico de reprodução. "
                "São grandezas diferentes, embora os símbolos se pareçam.")
    st.markdown("\n".join(f"- {f.text}" for f in interpret(result)))
    st.plotly_chart(charts.lines_figure("Novas infecções (βSI/N)", "Tempo (dias)", "Pessoas por dia",
                                        [("Novas infecções", result.t, result.incidence)]), key="sir_fig_new", **CHART)

SIM = Simulation(
    prefix="sir", area="Biologia", title="Propagação de doenças",
    lead="Cada pessoa está em um de três grupos: pode pegar a doença, está doente ou já se recuperou. "
         "**Mude os valores e veja como ela se espalha.**",
    notice=NOTICE,
    fields=(
        Field("n", "Quantas pessoas há no total? (N)", 100.0, 1000000.0, 1000.0, 100.0, 0),
        Field("i0", "Quantas já estão doentes? (I₀)", 1.0, 1000.0, 10.0, 1.0, 0, limits=lambda v: (1.0, v["n"])),
        Field("r0", "Quantas já se recuperaram? [R(0)]", 0.0, 1000.0, 0.0, 1.0, 0,
              limits=lambda v: (0.0, max(0.0, v["n"] - v["i0"]))),
        Field("beta", "Com que facilidade a doença passa? (β, por dia)", 0.0, 2.0, 0.4, 0.01, 2),
        Field("gamma", "Com que rapidez as pessoas se recuperam? (γ, por dia)", 0.02, 1.0, 0.1, 0.01, 2,
              help=lambda v: rate_help(v["beta"], v["gamma"])),
        Field("duration", "Por quantos dias? (T)", 1.0, 365.0, 160.0, 1.0, 0),
    ),
    params=Params, simulate=lambda p: simulate(p), presets=PRESETS, explain=explain,
    draw=_draw, what_if=_what_if, science=_science,
    series=lambda results: {"Doentes (% das pessoas)": "i"},
    scenario_figure=lambda items, s: charts.lines_figure(
        "Comparação de cenários", "Tempo (dias)", "Doentes (% das pessoas)",
        [(i.name, i.result.t, 100 * i.result.i / i.result.params.n) for i in items]),
    measure=lambda r, s: 100 * r.largest / r.params.n,
    table=lambda items: scenario_table(items, {
        "N": (lambda r: r.params.n, 0), "I₀": (lambda r: r.params.i0, 0), "R(0)": (lambda r: r.params.r0, 0),
        "β (1/dia)": (lambda r: r.params.beta, 2), "γ (1/dia)": (lambda r: r.params.gamma, 2),
        "T (dias)": (lambda r: r.params.duration, 0), "Máx. de doentes (%)": (lambda r: 100 * r.largest / r.params.n, 2),
        "Infectados até T": (lambda r: r.infected, 2)}),
    same_text="Os cenários comparados têm o mesmo máximo de doentes ({value}%).",
    rank_text="O maior máximo de doentes ao mesmo tempo é o de **{high}** ({high_value}%) "
              "e o menor, o de **{low}** ({low_value}%).",
    sections=SECTIONS, variables=VARIABLES,
    equations=(("Suscetíveis, quem pode pegar a doença:", r"\frac{dS}{dt}=-\frac{\beta SI}{N}"),
               ("Infectados, quem está doente:", r"\frac{dI}{dt}=\frac{\beta SI}{N}-\gamma I"),
               ("Recuperados:", r"\frac{dR}{dt}=\gamma I")),
    references=frozenset({"kermack1927", "murray2002"}),
)

def render():
    simulator.render(SIM)
