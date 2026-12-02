import numpy as np
import streamlit as st
from components import charts, simulator
from components.simulator import CHART, Field, Simulation, scenario_table
from content.physics import WAVES, WAVES_VARIABLES
from models.waves import SECONDS, STEP, Params, amplitude, simulate
from services.formatting import decimal
from services.waves import PRESETS, apply, compare, explain, frequency_error, interpret, options

def _draw(result):
    st.plotly_chart(charts.wave_figure(result, st.session_state.get("wav_instant", 0.0)), key="wav_fig", **CHART)
    st.slider("Instante (s)", 0.0, SECONDS, 0.0, STEP, key="wav_instant")
    st.caption("Use Executar e Pausar para ver as ondas andarem, ou o controle Instante para escolher um momento.")

def _what_if(result):
    choices = options(result.params)
    kind = st.selectbox("Pergunta", list(choices), format_func=choices.get, key="wav_question")
    if kind == "phase":
        value = float(st.slider("Novo atraso (graus)", 0, 360, 180, 5, key="wav_f_phase"))
    elif kind == "a2":
        value = st.slider("Multiplicar a altura da segunda onda por", 0.0, 2.0, 0.5, 0.05, key="wav_f_a2")
    else:
        value = st.slider("Multiplicar o ritmo atual por", 0.5, 2.0, 1.5, 0.05, key="wav_f_f")
    after = simulate(apply(result.params, kind, value))
    if kind == "f":
        st.markdown(f"Cada oscilação passaria de **{decimal(result.period, 2)} s** para **{decimal(after.period, 2)} s**.")
        t = np.linspace(0, SECONDS, 401)
        series = [(name, t, np.array([r.at(v)[2][0] for v in t])) for name, r in (("Antes", result), ("Depois", after))]
        figure = charts.lines_figure("Altura da soma na posição zero", "Tempo (s)", "Altura (m)", series)
    else:
        difference, percent = compare(result, after)
        extra = "" if percent is None else f" ({decimal(percent)}%)"
        st.markdown(f"A altura da soma mudaria em **{decimal(difference, 2)} m**{extra}.")
        figure = charts.lines_figure("Antes e depois da alteração", "Posição (m)", "Altura (m)",
                                     [("Antes", result.x, result.at(0)[2]), ("Depois", after.x, after.at(0)[2])])
    st.plotly_chart(figure, key="wav_fig_if", **CHART)

def _science(result):
    st.markdown("\n".join(f"- {f.text}" for f in interpret(result)))
    phases = np.linspace(0, 360, 361)
    figure = charts.lines_figure("Amplitude da soma e diferença de fase", "Diferença de fase (graus)", "Amplitude (m)",
                                 [("Amplitude", phases, np.array([amplitude(result.params, v) for v in phases]))])
    figure.add_scatter(x=[result.params.phase], y=[result.amplitude], mode="markers", name="Valor atual",
                       marker=dict(size=11, color="#F0C987"))
    st.plotly_chart(figure, key="wav_fig_phase", **CHART)

SIM = Simulation(
    prefix="wav", area="Física", title="Ondas e interferência",
    lead="Duas ondas se encontram. Elas podem se reforçar ou se cancelar. **Mude os valores e descubra.**",
    run_label="Calcular",
    fields=(
        Field("a1", "Qual a altura da primeira onda? (A₁, em metros)", 0.0, 2.0, 1.0, 0.1, 1),
        Field("a2", "Qual a altura da segunda onda? (A₂, em metros)", 0.0, 2.0, 1.0, 0.1, 1),
        Field("f", "Quantas oscilações por segundo? (f, em Hz)", 0.25, 2.0, 0.5, 0.25, 2,
              check=lambda v: frequency_error(v["f"])),
        Field("wavelength", "Qual a distância entre duas cristas? (λ, em metros)", 0.5, 10.0, 2.0, 0.5, 1),
        Field("phase", "Quanto uma está atrasada em relação à outra? (Δφ, em graus)", 0.0, 360.0, 0.0, 5.0, 0),
    ),
    params=Params, simulate=lambda p: simulate(p), presets=PRESETS, explain=explain,
    draw=_draw, what_if=_what_if, science=_science,
    series=lambda results: {"Soma das ondas": "sum"},
    scenario_figure=lambda items, s: charts.lines_figure(
        "Comparação de cenários, no instante zero", "Posição (m)", "Altura (m)",
        [(i.name, i.result.x, i.result.at(0)[2]) for i in items]),
    measure=lambda r, s: r.amplitude,
    table=lambda items: scenario_table(items, {
        "A₁ (m)": (lambda r: r.params.a1, 1), "A₂ (m)": (lambda r: r.params.a2, 1), "f (Hz)": (lambda r: r.params.f, 2),
        "λ (m)": (lambda r: r.params.wavelength, 1), "Δφ (graus)": (lambda r: r.params.phase, 0),
        "Altura da soma (m)": (lambda r: round(r.amplitude, 9), 2)}),
    same_text="Nos cenários comparados, a soma tem a mesma altura ({value} m).",
    rank_text="A soma mais alta é a de **{high}** ({high_value} m) e a mais baixa, a de **{low}** ({low_value} m).",
    sections=WAVES, variables=WAVES_VARIABLES,
    equations=(("Onda harmônica:", r"y(x,t)=A\,\mathrm{sen}(kx-\omega t+\varphi)"),
               ("Amplitude da soma:", r"A=\sqrt{A_1^2+A_2^2+2A_1A_2\cos\Delta\varphi}")),
    references=frozenset({"moebs2016"}),
)

def render():
    simulator.render(SIM)
