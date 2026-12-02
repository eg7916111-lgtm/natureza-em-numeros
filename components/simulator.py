"""Base comum dos simuladores: controles, execução, cenários e as duas camadas da página."""
from collections.abc import Callable
from dataclasses import dataclass
import logging
import math
import pandas as pd
import streamlit as st
from components.layout import area_tag, footer, section
from models.errors import ModelError
from content.leigos import LEIGOS
from references.catalog import REFERENCES
from services.formatting import fmt
from services.scenarios import LIMIT, ScenarioError, add_scenario, remove_scenario

log = logging.getLogger(__name__)
CHART = dict(theme=None, config={"displayModeBar": False})

@dataclass(frozen=True)
class Field:
    key: str
    label: str
    low: float
    high: float
    default: float
    step: float
    digits: int
    help: Callable | None = None      # valores -> texto
    limits: Callable | None = None    # valores -> (mínimo, máximo)
    check: Callable | None = None     # valores -> mensagem de erro ou None
    options: tuple = ()               # ((valor, nome), ...) para escolha em lista

@dataclass(frozen=True)
class Simulation:
    prefix: str
    area: str
    title: str
    lead: str
    fields: tuple
    params: type
    simulate: Callable
    presets: dict
    explain: Callable
    draw: Callable                    # resultado -> gráficos e legendas da primeira camada
    what_if: Callable                 # resultado -> bloco "E se...?"
    science: Callable                 # resultado -> interpretação científica
    series: Callable                  # resultados -> {rótulo: chave}
    scenario_figure: Callable         # (cenários, chave) -> figura
    measure: Callable                 # (resultado, chave) -> número comparado, ou None
    table: Callable                   # cenários -> DataFrame já formatado
    same_text: str
    rank_text: str
    sections: dict
    equations: tuple                  # (texto, latex)
    variables: list
    references: frozenset
    notice: str | None = None
    run_label: str = "Executar"

def _key(sim, name, suffix=""):
    return f"{sim.prefix}_{name}{suffix}"

def _set(sim, f, value):
    st.session_state[_key(sim, f.key)] = value
    st.session_state[_key(sim, f.key, "_n")] = value
    st.session_state[_key(sim, f.key, "_s")] = min(max(value, f.low), f.high)

def _sync(sim, f, suffix):
    value = st.session_state[_key(sim, f.key, suffix)]
    _set(sim, f, f.default if value is None else value)

def _load(sim, params):
    for f in sim.fields:
        _set(sim, f, float(getattr(params, f.key)))

def _restore(sim):
    for f in sim.fields:
        _set(sim, f, f.default)

def _read(sim):
    values = {f.key: st.session_state.get(_key(sim, f.key), f.default) for f in sim.fields}
    errors = {}
    for f in sim.fields:
        if _key(sim, f.key, "_n") not in st.session_state or _key(sim, f.key, "_s") not in st.session_state:
            _set(sim, f, values[f.key])
        if f.options:
            names = dict(f.options)
            st.selectbox(f.label, [float(k) for k in names], format_func=lambda k, n=names: n[int(k)],
                         key=_key(sim, f.key, "_n"), on_change=_sync, args=(sim, f, "_n"))
            continue
        form = f"%.{f.digits}f"
        st.slider(f.label, f.low, f.high, step=f.step, format=form, key=_key(sim, f.key, "_s"),
                  on_change=_sync, args=(sim, f, "_s"))
        st.number_input(f"{f.label}: valor exato", step=f.step, format=form, key=_key(sim, f.key, "_n"),
                        on_change=_sync, args=(sim, f, "_n"), label_visibility="collapsed")
        low, high = f.limits(values) if f.limits else (f.low, f.high)
        if not math.isfinite(values[f.key]) or not low <= values[f.key] <= high:
            errors[f.key] = f"Use um valor entre {fmt(low, f.digits)} e {fmt(high, f.digits)}."
            st.error(errors[f.key])
        elif f.check and f.check(values):
            errors[f.key] = f.check(values)
            st.error(errors[f.key])
        elif f.help:
            text = f.help(values)
            if text:
                st.caption(text)
    return values, errors

def safe(block, *args):
    try:
        block(*args)
    except ModelError as error:
        st.error(str(error))
    except Exception:
        log.exception("Falha no simulador")
        st.error("Não foi possível concluir esta parte da simulação. Restaure os valores padrão e tente de novo.")

def _run(sim, params):
    st.session_state[_key(sim, "result")] = sim.simulate(params)

def _apply_preset(sim, params):
    _load(sim, params)
    safe(_run, sim, params)

def _reset(sim):
    for name in ("result", "scenarios"):
        st.session_state.pop(_key(sim, name), None)

def _results(sim, result, values):
    if sim.params(**values) != result.params:
        st.warning("Os controles mudaram. O resultado abaixo é da configuração anterior. "
                   f"Selecione **{sim.run_label}** para atualizar.")
    st.subheader("O que aconteceu", anchor=False)
    first, *rest = sim.explain(result)
    st.markdown(first)
    sim.draw(result)
    for line in rest:
        st.markdown(line)
    st.caption("É um exemplo simplificado, com valores ilustrativos. Não é uma previsão da realidade.")

def _scenarios(sim, result):
    items = st.session_state.get(_key(sim, "scenarios"), [])
    name = st.text_input("Nome desta situação", key=_key(sim, "name"))
    full = len(items) >= LIMIT
    if full:
        st.caption("O limite é de quatro cenários. Remova um para salvar outro.")
    if st.button("Salvar cenário", disabled=full):
        try:
            st.session_state[_key(sim, "scenarios")] = add_scenario(items, name, result)
        except ScenarioError as error:
            st.error(str(error))
        else:
            st.rerun()
    if not items:
        return
    choices = sim.series([s.result for s in items])
    series = choices[st.radio("Situação comparada", list(choices), horizontal=True, key=_key(sim, "cmp_model"))]
    st.plotly_chart(sim.scenario_figure(items, series), key=_key(sim, "fig_cmp"), **CHART)
    ranked = [(sim.measure(s.result, series), s.name) for s in items]
    ranked = sorted((r for r in ranked if r[0] is not None), reverse=True)
    if len(ranked) > 1:
        (high, high_name), (low, low_name) = ranked[0], ranked[-1]
        if math.isclose(high, low, rel_tol=1e-9):
            st.markdown(sim.same_text.format(value=fmt(high)))
        else:
            st.markdown(sim.rank_text.format(high=high_name, low=low_name, high_value=fmt(high), low_value=fmt(low)))
    st.dataframe(sim.table(items), hide_index=True)
    target = st.selectbox("Situação a remover", [s.name for s in items], key=_key(sim, "remove"))
    if st.button("Remover cenário"):
        st.session_state[_key(sim, "scenarios")] = remove_scenario(items, target)
        st.rerun()

def scenario_table(items, columns):
    """columns: {título: (função do resultado, casas decimais)}"""
    def cell(value, digits):
        return "não se aplica" if value is None else fmt(value, digits)
    return pd.DataFrame([{"Cenário": s.name, **{title: cell(get(s.result), digits)
                                                 for title, (get, digits) in columns.items()}} for s in items])

def basics(prefix):
    """Quadro "Antes de começar": o experimento explicado para quem nunca estudou o assunto."""
    text = LEIGOS.get(prefix)
    if not text:
        return
    with st.container(key="leigo"):
        st.html('<p class="leigo-titulo">Antes de começar</p>')
        blocks = list(text["blocos"].items())
        for row in (blocks[:2], blocks[2:]):
            for column, (title, body) in zip(st.columns(2, gap="large"), row):
                with column:
                    st.html(f'<p class="leigo-bloco">{title}</p>')
                    st.markdown(body)
        with st.expander("Palavras que aparecem aqui"):
            st.markdown("\n".join(f"- **{word}:** {meaning}" for word, meaning in text["palavras"].items()))

def render(sim):
    area_tag(sim.area)
    st.title(sim.title, anchor=False)
    st.markdown(sim.lead)
    if sim.notice:
        st.info(sim.notice)
    basics(sim.prefix)
    if _key(sim, "started") not in st.session_state:
        st.session_state[_key(sim, "started")] = True
        safe(lambda: _run(sim, sim.params(**{f.key: f.default for f in sim.fields})))
    st.markdown("**Experimente uma situação:**")
    with st.container(key="presets", horizontal=True):
        for name, params in sim.presets.items():
            st.button(name, on_click=_apply_preset, args=(sim, params))
    right, left = st.columns([2, 1], gap="large")
    with left, st.container(key="controls"):
        st.markdown("**Ou escolha seus valores**")
        values, errors = _read(sim)
        if st.button(sim.run_label, type="primary", disabled=bool(errors)):
            safe(lambda: _run(sim, sim.params(**values)))
            st.toast("Resultado atualizado.")
        st.button("Restaurar padrão", on_click=_restore, args=(sim,))
        st.button("Reiniciar", on_click=_reset, args=(sim,))
    result = st.session_state.get(_key(sim, "result"))
    with right:
        if result is None:
            st.markdown(f"Escolha uma situação ou ajuste os valores e selecione **{sim.run_label}**.")
        else:
            safe(_results, sim, result, values)
    if result is not None:
        section("E se...?")
        st.markdown("Mude uma coisa só e compare o antes com o depois.")
        safe(sim.what_if, result)
        section("Comparar situações")
        st.markdown("Dê um nome ao resultado atual e guarde-o. Depois mude os valores, calcule de novo e guarde outro.")
        safe(_scenarios, sim, result)
    section("Entenda a ciência por trás")
    st.markdown("Selecione um título para abrir.")
    for name in ("Introdução", "O fenômeno", "Fundamentação teórica"):
        with st.expander(name):
            st.markdown(sim.sections[name])
    with st.expander("O modelo matemático"):
        for text, latex in sim.equations:
            st.markdown(text)
            st.latex(latex)
    with st.expander("Variáveis"):
        st.table(pd.DataFrame(sim.variables).set_index("Símbolo"))
    if result is not None:
        with st.expander("Interpretação científica dos resultados"):
            safe(sim.science, result)
    with st.expander("Limitações"):
        st.markdown(sim.sections["Limitações"])
    with st.expander("Referências"):
        for ref in (r for r in REFERENCES if r.id in sim.references):
            st.markdown(f"{ref.abnt} Fundamenta: {ref.supports}.")
    footer()
