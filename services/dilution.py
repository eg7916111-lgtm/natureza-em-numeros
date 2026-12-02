"""Explicações, interpretação e alterações da diluição e mistura."""
from dataclasses import replace
import math
from models.dilution import Params, Result
from services.formatting import decimal, fmt
from services.interpretation import Finding

PRESETS = {
    "Pouca água": Params(2, 100, 0, 50),
    "Muita água": Params(2, 100, 0, 900),
    "Misturar com outra mais fraca": Params(2, 100, 0.5, 200),
    "Misturar com outra mais forte": Params(1, 100, 3, 100),
}

def options(p: Params) -> dict[str, str]:
    out = {"c2": "E se o líquido acrescentado tivesse outra concentração?"}
    if p.v2 > 0:
        out["v2"] = "E se fosse acrescentado mais ou menos líquido?"
    if p.c1 > 0:
        out["c1"] = "E se a solução do começo fosse duas vezes mais concentrada?"
    return out

def apply(p: Params, kind: str, value: float) -> Params:
    if kind == "c1":
        return replace(p, c1=2 * p.c1)
    if kind == "c2" and 0 <= value <= 10:
        return replace(p, c2=value)
    if kind == "v2" and 0 <= value <= 3:
        return replace(p, v2=p.v2 * value)
    raise ValueError("Alteração inválida.")

def compare(before: Result, after: Result) -> float:
    return after.final - before.final

def kind(s: Result) -> str:
    p = s.params
    if p.v2 == 0:
        return "nothing"
    if math.isclose(p.c1, p.c2, rel_tol=1e-12, abs_tol=1e-12):
        return "same"
    if p.c2 == 0:
        return "dilution"
    return "weaker" if s.final < p.c1 else "stronger"

def explain(s: Result) -> list[str]:
    p, k = s.params, kind(s)
    if k == "nothing":
        return [f"Nada foi acrescentado, então a solução continua com {decimal(p.c1, 3)} mol por litro."]
    if k == "same":
        return [f"As duas soluções têm a mesma concentração, então a mistura continua com {decimal(p.c1, 3)} mol por litro."]
    change = f"de {decimal(p.c1, 3)} para {decimal(s.final, 3)} mol por litro."
    if k == "dilution":
        return [f"A solução ficou mais fraca, {change}",
                "Como no preparo de um suco, a água aumenta o volume, mas a quantidade de substância continua a mesma.",
                f"O volume passou de {decimal(p.v1, 0)} para {decimal(s.volume, 0)} mL."]
    word = "fraca" if k == "weaker" else "forte"
    return [f"A mistura ficou mais {word} que a solução do começo, {change}",
            "O resultado fica sempre entre as concentrações das duas soluções.",
            f"O volume passou de {decimal(p.v1, 0)} para {decimal(s.volume, 0)} mL."]

def interpret(s: Result) -> list[Finding]:
    p, k = s.params, kind(s)
    out = [Finding(k, {
        "nothing": "Com volume acrescentado nulo, a concentração não se altera.",
        "same": "Com C₁ = C₂, a concentração não se altera.",
        "dilution": f"Diluição: C₁V₁ = C₂V₂, com {fmt(p.c1, 4)} × {fmt(p.v1)} = {fmt(s.final, 4)} × {fmt(s.volume)}.",
        "weaker": "Mistura com solução menos concentrada.",
        "stronger": "Mistura com solução mais concentrada."}[k]),
        Finding("moles", f"A quantidade total de soluto é {fmt(s.moles)} mmol, em {fmt(s.volume)} mL.")]
    return out
