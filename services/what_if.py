from dataclasses import replace
from models.population import Params, Result

def options(p: Params) -> dict[str, str]:
    out = {"n0": "E se houvesse o dobro de animais no começo?"}
    if p.r >= 0:
        out["k"] = "E se o ambiente sustentasse só a metade?"
    if p.r != 0:
        out["r"] = "E se eles se multiplicassem em outro ritmo?"
    return out

def apply(p: Params, kind: str, factor: float) -> Params:
    if kind == "n0":
        return replace(p, n0=p.n0 * 2)
    if kind == "k":
        return replace(p, k=p.k / 2)
    if kind == "r" and 0.5 <= factor <= 1.5:
        return replace(p, r=p.r * factor)
    raise ValueError("Alteração inválida.")

def compare(before: Result, after: Result, model: str) -> tuple[float, float]:
    a, b = (x.exp_n[-1] if model == "exp" else x.log_n[-1] for x in (before, after))
    return float(b - a), float(100 * (b - a) / a)
