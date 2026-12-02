"""Explicações, interpretação e alterações da equação de Arrhenius."""
from dataclasses import replace
import math
from models.arrhenius import R, Params, Result
from services.formatting import decimal, fmt
from services.interpretation import Finding

PRESETS = {
    "Dia frio": Params(11, 60, 278.15),
    "Dia quente": Params(11, 60, 308.15),
    "Reação fácil": Params(11, 20, 298.15),
    "Reação difícil": Params(11, 120, 298.15),
}
QUESTIONS = {
    "temperature": "E se a temperatura mudasse?",
    "energy": "E se a barreira de energia fosse maior ou menor?",
}
LIMITS = {"temperature": (-30, 30), "energy": (0.5, 1.5)}

def apply(p: Params, kind: str, value: float) -> Params:
    low, high = LIMITS.get(kind, (1, 0))
    if not low <= value <= high:
        raise ValueError("Alteração inválida.")
    if kind == "temperature":
        return replace(p, temperature=p.temperature + value)
    return replace(p, energy=p.energy * value)

def compare(before: Result, after: Result) -> float:
    """Quantas vezes a constante de velocidade é multiplicada."""
    return float(math.exp(after.ln_k(after.params.temperature) - before.ln_k(before.params.temperature)))

def times(factor: float) -> str:
    if math.isclose(factor, 1, rel_tol=1e-9):
        return "a reação teria a mesma rapidez"
    number, word = (factor, "rápida") if factor > 1 else (1 / factor, "lenta")
    if number >= 1e6:
        return f"a reação ficaria mais de um milhão de vezes mais {word}"
    digits = 0 if number >= 100 else 2
    return f"a rapidez seria {'multiplicada' if factor > 1 else 'dividida'} por {decimal(number, digits)}"

def explain(s: Result) -> list[str]:
    p = s.params
    out = [f"A {decimal(s.celsius)} °C, se a temperatura subisse 10 °C, {times(float(s.ratio(p.temperature + 10)))}."]
    if p.temperature > 10:
        out.append(f"Se descesse 10 °C, {times(float(s.ratio(p.temperature - 10)))}.")
    out.append("Com mais calor, uma parte maior das moléculas tem energia para vencer a barreira e reagir.")
    return out

def interpret(s: Result) -> list[Finding]:
    p = s.params
    fraction = math.exp(-1000 * p.energy / (R * p.temperature))
    return [Finding("constant", f"k = {fmt(s.constant)} 1/s a {fmt(p.temperature)} K ({decimal(s.celsius, 2)} °C)."),
            Finding("fraction", f"O fator exponencial e^(−Ea/RT) vale {fmt(fraction)}."),
            Finding("ratio", f"k(T + 10 K)/k(T) = {fmt(float(s.ratio(p.temperature + 10)))}."),
            Finding("slope", f"No gráfico de ln k em função de 1/T, a inclinação é −Ea/R = {fmt(-1000 * p.energy / R)} K.")]
