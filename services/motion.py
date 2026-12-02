"""Explicações, interpretação e alterações do movimento."""
from dataclasses import replace
import math
from models.motion import Params, Result
from services.formatting import decimal
from services.interpretation import Finding

PRESETS = {
    "Velocidade constante": Params(0, 10, 0, 12),
    "Acelerando": Params(0, 0, 2, 12),
    "Freando até parar": Params(0, 10, -2, 5),
    "Vai e volta": Params(0, 10, -2, 12),
}

def options(p: Params) -> dict[str, str]:
    out = {}
    if p.v0 != 0:
        out["double"] = "E se a velocidade no começo fosse o dobro?"
        out["reverse"] = "E se ele começasse no sentido contrário?"
    if p.a != 0:
        out["a"] = "E se a velocidade mudasse em outro ritmo?"
    return out

def apply(p: Params, kind: str, factor: float) -> Params:
    if kind == "double":
        return replace(p, v0=2 * p.v0)
    if kind == "reverse":
        return replace(p, v0=-p.v0)
    if kind == "a" and 0.5 <= factor <= 1.5:
        return replace(p, a=p.a * factor)
    raise ValueError("Alteração inválida.")

def compare(before: Result, after: Result) -> float:
    return float(after.s[-1] - before.s[-1])

def _differs(s: Result) -> bool:
    return not math.isclose(s.distance, abs(s.displacement), rel_tol=1e-9, abs_tol=1e-9)

def explain(s: Result) -> list[str]:
    p = s.params
    if p.v0 == 0 and p.a == 0:
        return [f"O carrinho ficou parado na posição {decimal(p.s0)} m o tempo todo."]
    out = [f"O carrinho foi da posição {decimal(p.s0)} m para a posição {decimal(s.s[-1])} m."]
    if p.a == 0:
        out.append("A velocidade não mudou: ele percorreu a mesma distância a cada segundo.")
    elif s.turns:
        out.append(f"Ele foi freando, parou por um instante aos {decimal(s.stop_time)} s e voltou, cada vez mais rápido.")
    elif s.stops_at_end:
        out.append(f"Ele foi freando e parou exatamente no fim, aos {decimal(s.stop_time)} s.")
    elif p.v0 * p.a < 0:
        out.append(f"Ele foi freando, mas ainda andava a {decimal(abs(s.v[-1]))} m/s no fim.")
    else:
        out.append(f"Ele andou cada vez mais rápido e chegou a {decimal(abs(s.v[-1]))} m/s.")
    if _differs(s):
        out.append(f"No total, ele andou {decimal(s.distance)} m, mas terminou a {decimal(abs(s.displacement))} m "
                   "de onde começou, porque andou nos dois sentidos.")
    return out

def interpret(s: Result) -> list[Finding]:
    p = s.params
    out = [Finding("final", f"s(0) = {decimal(p.s0, 2)} m e s(T) = {decimal(s.s[-1], 2)} m.")]
    if p.a == 0:
        out.append(Finding("rest", "Com v₀ = 0 e a = 0, o corpo permanece em repouso.") if p.v0 == 0 else
                   Finding("uniform", f"Com a = 0, o movimento é uniforme, com v = {decimal(p.v0, 2)} m/s."))
    else:
        out.append(Finding("varied", "O movimento é uniformemente variado, com "
                           f"v(T) = {decimal(s.v[-1], 2)} m/s."))
        if s.turns:
            out.append(Finding("turn", f"O sentido se inverte em t = −v₀/a = {decimal(s.stop_time, 2)} s."))
        elif s.stops_at_end:
            out.append(Finding("stop", f"A velocidade se anula em t = T = {decimal(s.stop_time, 2)} s, sem inversão."))
    if _differs(s):
        out.append(Finding("distance", f"O deslocamento é {decimal(s.displacement, 2)} m e a distância percorrida, "
                           f"{decimal(s.distance, 2)} m."))
    return out
