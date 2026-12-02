"""Explicações, interpretação e alterações do modelo SIR."""
from dataclasses import replace
import math
from models.sir import Params, Result
from services.formatting import decimal, fmt
from services.interpretation import Finding
from services.plain import number

PRESETS = {
    "Espalha pouco": Params(1000, 10, 0, 0.08, 0.1, 160),
    "Espalha muito": Params(1000, 10, 0, 0.5, 0.1, 160),
    "Metade já imune": Params(1000, 10, 500, 0.4, 0.1, 160),
}
LIMITS = {"beta": (0.25, 2.0), "infection": (0.5, 1.5), "immune": (0.0, 0.9)}

def options(p: Params) -> dict[str, str]:
    out = {"infection": "E se cada pessoa ficasse doente por mais ou menos tempo?"}
    if p.beta > 0:
        out["beta"] = "E se a doença passasse com mais ou menos facilidade?"
    if p.n - p.i0 - p.r0 > 0:
        out["immune"] = "E se parte das pessoas já estivesse imune?"
    return out

def apply(p: Params, kind: str, value: float) -> Params:
    low, high = LIMITS.get(kind, (1, 0))
    if not low <= value <= high:
        raise ValueError("Alteração inválida.")
    if kind == "beta":
        return replace(p, beta=p.beta * value)
    if kind == "infection":
        return replace(p, gamma=p.gamma / value)
    return replace(p, r0=p.r0 + value * (p.n - p.i0 - p.r0))

def compare(before: Result, after: Result) -> tuple[float, float]:
    difference = after.largest - before.largest
    return difference, 100 * difference / before.largest

def rate_help(beta: float, gamma: float) -> str:
    return (f"Cada pessoa fica doente por cerca de {decimal(1 / gamma, 1)} dias e, no início, se quase todos puderem "
            f"pegar a doença, passa para {decimal(beta / gamma, 1)} pessoas, em média.")

def explain(s: Result) -> list[str]:
    p = s.params
    if p.beta == 0:
        out = ["Ninguém pegou a doença de outra pessoa: o número de doentes só diminuiu."]
    elif s.effective <= 1:
        out = ["A doença não chegou a crescer: no início, cada doente a passa para 1 pessoa ou menos, em média."]
    elif s.peak_value is None:
        out = ["O número de doentes ainda estava crescendo quando a simulação acabou."]
    else:
        out = [f"O número de doentes cresceu até por volta do dia {decimal(s.peak_time, 0)}, quando chegou a "
               f"{number(s.peak_value)} pessoas ao mesmo tempo, e depois caiu."]
    out.append(f"No total, {number(s.infected)} de {number(p.n)} pessoas tiveram a doença até o fim, "
               f"contando as que já estavam doentes no começo ({decimal(100 * s.infected / p.n, 1)}%).")
    if s.basic > 1:
        out.append(f"Neste modelo, se mais de {decimal(100 * (1 - 1 / s.basic), 0)}% das pessoas já estivessem imunes, "
                   "a doença não conseguiria crescer.")
    if s.i[-1] >= 1:
        out.append("No fim ainda havia gente doente, então o total poderia aumentar.")
    return out

def interpret(s: Result) -> list[Finding]:
    p = s.params
    out = [Finding("numbers", f"ℛ₀ = β/γ = {fmt(s.basic)} e ℛₑ(0) = ℛ₀S(0)/N = {fmt(s.effective)}.")]
    if p.beta == 0:
        out.append(Finding("no_transmission", "Sem transmissão, I decai exponencialmente com meia-vida de "
                           f"{fmt(math.log(2) / p.gamma)} dias."))
    elif s.effective <= 1:
        out.append(Finding("no_growth", "Como ℛₑ(0) ≤ 1, não há crescimento inicial de I."))
    elif s.peak_value is None:
        out.append(Finding("peak_later", "O pico de I fica fora do período simulado."))
    else:
        out.append(Finding("peak", f"O pico de I é de {fmt(s.peak_value)} pessoas ({fmt(100 * s.peak_value / p.n)}% de N), "
                           f"em t = {fmt(s.peak_time)} dias."))
    if s.basic > 1:
        out.append(Finding("threshold", f"O limiar 1 − 1/ℛ₀ corresponde a {fmt(100 * (1 - 1 / s.basic))}% da população "
                           "imune, sob as hipóteses do modelo."))
    out.append(Finding("infected", f"Infectados até T, incluindo os iniciais: {fmt(s.infected)} "
                       f"({fmt(100 * s.infected / p.n)}% de N)."))
    if s.i[-1] >= 1:
        out.append(Finding("ongoing", "A transmissão ainda não terminou no fim do período, pois I(T) ≥ 1."))
    return out
