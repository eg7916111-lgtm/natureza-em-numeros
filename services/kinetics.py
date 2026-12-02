"""Explicações, interpretação e alterações da cinética de primeira ordem."""
from dataclasses import replace
from models.arrhenius import Params as Heat, simulate as arrhenius
from models.kinetics import Params, Result
from services.formatting import decimal, fmt
from services.interpretation import Finding

PRESETS = {
    "Reação lenta": Params(1, 0.01, 60),
    "Reação rápida": Params(1, 0.2, 60),
    "Pouca substância": Params(0.1, 0.05, 60),
}
QUESTIONS = {
    "a0": "E se houvesse o dobro da substância no começo?",
    "k": "E se a reação tivesse outro ritmo?",
    "temperature": "E se a temperatura mudasse?",
}
LIMITS = {"a0": (1, 2), "k": (0.5, 2), "temperature": (-20, 40)}
REFERENCE_ENERGY, REFERENCE_TEMPERATURE = 50.0, 298.15  # ilustrativos

def apply(p: Params, kind: str, value: float) -> Params:
    low, high = LIMITS.get(kind, (1, 0))
    if not low <= value <= high:
        raise ValueError("Alteração inválida.")
    if kind == "a0":
        return replace(p, a0=2 * p.a0)
    if kind == "k":
        return replace(p, k=p.k * value)
    heat = arrhenius(Heat(0, REFERENCE_ENERGY, REFERENCE_TEMPERATURE))
    return replace(p, k=p.k * float(heat.ratio(REFERENCE_TEMPERATURE + value)))

def compare(before: Result, after: Result) -> float:
    return float(after.a[-1] - before.a[-1])

def explain(s: Result) -> list[str]:
    out = [f"Em {decimal(s.params.duration, 0)} minutos, {decimal(s.converted)}% da substância se transformou em outra."]
    if s.half <= s.params.duration:
        out.append(f"A cada {decimal(s.half)} minutos, a quantidade que resta cai pela metade.")
    else:
        out.append(f"A metade só se transformaria em {decimal(s.half)} minutos, depois do fim da simulação.")
    if s.converted >= 99:
        out.append("No fim, quase não havia mais substância para reagir.")
    out.append("A reação é mais rápida no começo, quando há mais substância, e mais lenta depois.")
    return out

def interpret(s: Result) -> list[Finding]:
    out = [Finding("final", f"[A](t) = {fmt(float(s.a[-1]), 4)} mol/L ao fim, conversão de {fmt(s.converted)}%."),
           Finding("half", f"A meia-vida é ln 2/k = {fmt(s.half)} min e não depende de [A]₀."),
           Finding("rate", f"A velocidade k[A] cai de {fmt(float(s.rate[0]), 4)} para "
                   f"{fmt(float(s.rate[-1]), 4)} mol/(L·min).")]
    if s.converted >= 99:
        out.append(Finding("complete", "A conversão supera 99%."))
    return out
