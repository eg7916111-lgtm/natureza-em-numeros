"""Explicações, interpretação e alterações do modelo de predadores e presas."""
from dataclasses import replace
from models.predator_prey import Params, Result
from services.formatting import decimal, fmt
from services.interpretation import Finding
from services.plain import number

PRESETS = {
    "Poucas raposas": Params(1, 0.1, 0.075, 1.5, 20, 3, 30),
    "Muitas raposas": Params(1, 0.1, 0.075, 1.5, 20, 35, 30),
    "Equilíbrio": Params(1, 0.1, 0.075, 1.5, 20, 10, 30),
}
QUESTIONS = {
    "x0": "E se houvesse o dobro de coelhos no começo?",
    "y0": "E se houvesse o dobro de raposas no começo?",
    "alpha": "E se os coelhos se multiplicassem em outro ritmo?",
    "beta": "E se as raposas caçassem em outro ritmo?",
    "gamma": "E se as raposas morressem em outro ritmo?",
}

def apply(p: Params, kind: str, factor: float) -> Params:
    if kind in ("x0", "y0"):
        factor = 2
    elif kind not in QUESTIONS or not 0.5 <= factor <= 1.5:
        raise ValueError("Alteração inválida.")
    return replace(p, **{kind: getattr(p, kind) * factor})

def compare(before: Result, after: Result, series: str) -> tuple[float, float]:
    a, b = (float(getattr(r, series).max()) for r in (before, after))
    return b - a, 100 * (b - a) / a

def below_one(s: Result) -> bool:
    return min(s.x.min(), s.y.min()) < 1

def explain(s: Result) -> list[str]:
    if s.at_equilibrium:
        out = [f"Nada muda: com {number(s.params.x0)} coelhos e {number(s.params.y0)} raposas, "
               "os nascimentos e as mortes se compensam nos dois grupos."]
    else:
        out = [f"O número de coelhos variou de {number(s.x.min())} a {number(s.x.max())}, "
               f"e o de raposas, de {number(s.y.min())} a {number(s.y.max())}."]
        if s.period is not None:
            out.append(f"O ciclo se repete a cada {decimal(s.period, 1)} anos, mais ou menos.")
        else:
            out.append("O tempo escolhido é curto demais para ver o ciclo se repetir.")
        if s.lag is not None:
            out.append("O maior número de raposas vem depois do maior número de coelhos, "
                       f"cerca de {decimal(s.lag, 1)} anos mais tarde.")
    if below_one(s):
        out.append("Atenção: algum grupo ficou com menos de 1 animal e depois pôde se recuperar. Na vida real, "
                   "ele teria desaparecido. O cálculo permite isso porque aceita frações de animal.")
    return out

def interpret(s: Result) -> list[Finding]:
    ex, ey = s.equilibrium
    out = [Finding("equilibrium", f"O equilíbrio não trivial é x* = γ/δ = {fmt(ex)} presas e "
                   f"y* = α/β = {fmt(ey)} predadores.")]
    if s.at_equilibrium:
        out.append(Finding("constant", "As condições iniciais coincidem com o equilíbrio, e as populações são constantes."))
    else:
        out.append(Finding("range", f"As presas variam de {fmt(s.x.min())} a {fmt(s.x.max())} e os predadores, "
                           f"de {fmt(s.y.min())} a {fmt(s.y.max())}, no período simulado."))
        if s.period is not None:
            out.append(Finding("period", f"O período medido entre picos de presas é {fmt(s.period)} anos. A aproximação "
                               f"linear 2π/√(αγ), válida para pequenas oscilações, dá {fmt(s.linear_period)} anos."))
        else:
            out.append(Finding("short", "A duração não permite medir o período."))
        if s.lag is not None:
            out.append(Finding("lag", f"O pico de predadores ocorre, em média, {fmt(s.lag)} anos após o de presas."))
    if below_one(s):
        out.append(Finding("below_one", "Alguma população fica abaixo de 1 indivíduo. O resultado não tem sentido "
                           "biológico nesse trecho, pois o modelo trata a população como contínua."))
    return out
