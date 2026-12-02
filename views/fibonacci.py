import streamlit as st
from components import charts, simulator
from components.simulator import CHART, Field, Simulation, scenario_table
from content.mathematics import FIBONACCI, FIBONACCI_VARIABLES
from models.fibonacci import GOLDEN_ANGLE, PHI, Params, seeds, simulate
from services.fibonacci import PRESETS, QUESTIONS, apply, explain, interpret
from services.formatting import decimal

def _integer(key):
    return lambda v: None if v[key] == int(v[key]) else "Informe um número inteiro."

def _ratios(result, name):
    return name, [n for n, _ in result.ratios], [r for _, r in result.ratios]

def _draw(result):
    if result.is_fibonacci:
        st.plotly_chart(charts.squares_figure(result.squares()), key="fib_fig_sq", **CHART)
        st.caption("O lado de cada quadrado é um número da sequência. Cada quadrado novo se encaixa no retângulo anterior.")
    if result.ratios:
        n = [k for k, *_ in result.ratios]
        st.plotly_chart(charts.lines_figure("Cada número dividido pelo anterior", "Posição na sequência", "Razão",
                        [_ratios(result, "Razão"), ("Número de ouro", n, [PHI] * len(n))]), key="fib_fig", **CHART)
        st.caption("Linha cheia: a divisão de cada número pelo anterior. Linha tracejada: o número de ouro, cerca de 1,618.")

def _what_if(result):
    kind = st.selectbox("Pergunta", list(QUESTIONS), format_func=QUESTIONS.get, key="fib_question")
    if kind == "angle":
        angle = st.slider("Ângulo entre uma semente e a seguinte (graus)", 100.0, 180.0, 137.5, 0.1, key="fib_f_angle")
        st.markdown(f"A diferença para o ângulo áureo, {decimal(GOLDEN_ANGLE, 2)}°, é de "
                    f"**{decimal(angle - GOLDEN_ANGLE, 2)}°**. Perto dele, as sementes se espalham por igual. "
                    "Longe dele, sobram espaços vazios.")
        st.plotly_chart(charts.seeds_figure(*seeds(angle)), key="fib_fig_if", **CHART)
        return
    if kind == "terms":
        value = st.slider("Números a mais", 0, 20, 5, 1, key="fib_f_terms")
    else:
        value = st.slider("Segundo número", 0, 50, 7, 1, key="fib_f_second")
    after = simulate(apply(result.params, kind, value))
    if result.last_ratio is None or after.last_ratio is None:
        st.markdown("Com dois zeros, não há divisão possível para comparar.")
        return
    st.markdown(f"A última divisão passaria de **{decimal(result.last_ratio, 5)}** para **{decimal(after.last_ratio, 5)}**.")
    st.plotly_chart(charts.lines_figure("Antes e depois da alteração", "Posição na sequência", "Razão",
                    [_ratios(result, "Antes"), _ratios(after, "Depois")]), key="fib_fig_if", **CHART)

SIM = Simulation(
    prefix="fib", area="Matemática", title="Sequência de Fibonacci",
    lead="Some os dois últimos números para achar o próximo. O que aparece? **Mude os valores e descubra.**",
    fields=(
        Field("first", "Qual o primeiro número?", 0.0, 50.0, 0.0, 1.0, 0, check=_integer("first")),
        Field("second", "Qual o segundo número?", 0.0, 50.0, 1.0, 1.0, 0, check=_integer("second")),
        Field("terms", "Quantos números? (n)", 3.0, 40.0, 12.0, 1.0, 0, check=_integer("terms")),
    ),
    params=Params, simulate=lambda p: simulate(p), presets=PRESETS, explain=explain, draw=_draw, what_if=_what_if,
    science=lambda r: st.markdown("\n".join(f"- {f.text}" for f in interpret(r))),
    series=lambda results: {"Razão entre números seguidos": "ratio"},
    scenario_figure=lambda items, s: charts.lines_figure("Comparação de cenários", "Posição na sequência", "Razão",
                                                         [_ratios(i.result, i.name) for i in items]),
    measure=lambda r, s: r.last_ratio,
    table=lambda items: scenario_table(items, {
        "Primeiro": (lambda r: r.params.first, 0), "Segundo": (lambda r: r.params.second, 0),
        "Quantidade": (lambda r: r.params.terms, 0), "Último número": (lambda r: r.values[-1], 0),
        "Última razão": (lambda r: r.last_ratio, 6)}),
    same_text="Os cenários comparados terminam na mesma razão ({value}).",
    rank_text="A maior última razão é a de **{high}** ({high_value}) e a menor, a de **{low}** ({low_value}).",
    sections=FIBONACCI, variables=FIBONACCI_VARIABLES,
    equations=(("Regra da sequência:", r"F(n)=F(n-1)+F(n-2)"), ("Número de ouro:", r"\varphi=\frac{1+\sqrt{5}}{2}")),
    references=frozenset({"markowsky1992", "vogel1979"}),
)

def render():
    simulator.render(SIM)
