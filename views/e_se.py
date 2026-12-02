from dataclasses import replace
import importlib
import streamlit as st
from components.layout import area_tag, footer
from components.simulator import CHART, safe
from services.formatting import decimal, fmt
from services.scenarios import Scenario
from views.areas import SIMULATIONS

def _catalog():
    return {title: name for group in SIMULATIONS.values() for name, (title, _) in group.items()}

def _suggestion(field, low, high):
    """Um valor inicial diferente do padrão, para a página já abrir com uma comparação."""
    target = 2 * field.default if field.default > 0 else (field.default + high) / 2
    if not low <= target <= high:
        target = (low + field.default) / 2 if field.default > low else (field.default + high) / 2
    value = round(low + round((target - low) / field.step) * field.step, field.digits)
    return min(max(value, low), high)

def _compare(sim, field, value):
    start = sim.params(**{f.key: f.default for f in sim.fields})
    before, after = sim.simulate(start), sim.simulate(replace(start, **{field.key: value}))
    old = dict(field.options)[int(field.default)] if field.options else decimal(field.default, field.digits)
    new = dict(field.options)[int(value)] if field.options else decimal(value, field.digits)
    if old == new:
        st.info("O valor é igual ao do começo. Escolha outro para ver a diferença.")
        return
    st.markdown(f"**{field.label}** passou de **{old}** para **{new}**. Todos os outros valores continuam iguais.")
    left, right = st.columns(2, gap="large")
    for column, name, result in ((left, "Antes", before), (right, "Depois", after)):
        with column:
            st.subheader(name, anchor=False)
            for line in sim.explain(result):
                st.markdown(line)
    for label, series in sim.series([before, after]).items():
        a, b = sim.measure(before, series), sim.measure(after, series)
        if a is not None and b is not None:
            st.markdown(f"{label}: **{fmt(a)}** antes, **{fmt(b)}** depois, diferença de **{fmt(b - a)}**.")
    series = next(iter(sim.series([before, after]).values()))
    st.plotly_chart(sim.scenario_figure([Scenario("Antes", before), Scenario("Depois", after)], series),
                    key="es_fig", **CHART)

def render():
    st.title("E se...?", anchor=False)
    st.markdown("Escolha uma simulação, mude **uma coisa só** e veja o que acontece. Tudo é calculado na hora, pelo mesmo "
                "modelo da simulação. A comparação parte dos valores iniciais de cada página.")
    names = _catalog()
    title = st.selectbox("Qual simulação?", list(names), key="es_sim")
    sim = importlib.import_module(f"views.{names[title]}").SIM
    area_tag(sim.area)
    if sim.notice:
        st.info(sim.notice)
    fields = {f.label: f for f in sim.fields}
    field = fields[st.selectbox("O que você quer mudar?", list(fields), key=f"es_field_{sim.prefix}")]
    key = f"es_value_{sim.prefix}_{field.key}"
    if field.options:
        names = dict(field.options)
        value = float(st.selectbox("Para qual?", list(names), index=min(1, len(names) - 1), format_func=names.get, key=key))
    else:
        low, high = field.low, field.high
        if field.limits:
            start = {f.key: f.default for f in sim.fields}
            a, b = field.limits(start)
            low, high = max(low, a), min(high, b)
        value = st.slider("Qual seria o novo valor?", low, high, _suggestion(field, low, high), field.step, f"%.{field.digits}f", key=key)
    safe(_compare, sim, field, value)
    footer()
