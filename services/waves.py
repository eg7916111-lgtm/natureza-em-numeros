"""Explicações, interpretação e alterações da superposição de ondas."""
from dataclasses import replace
import math
from models.waves import Params, Result
from services.formatting import decimal
from services.interpretation import Finding

PRESETS = {
    "Elas se reforçam": Params(1, 1, 0.5, 2, 0),
    "Elas se cancelam": Params(1, 1, 0.5, 2, 180),
    "Meio-termo": Params(1, 1, 0.5, 2, 90),
    "Uma onda só": Params(1, 0, 0.5, 2, 0),
}
LIMITS = {"phase": (0, 360), "a2": (0, 2), "f": (0.5, 2)}

def options(p: Params) -> dict[str, str]:
    out = {"phase": "E se o atraso entre elas fosse outro?"}
    if p.a2 > 0:
        out["a2"] = "E se a segunda onda fosse mais alta ou mais baixa?"
    out["f"] = "E se elas oscilassem em outro ritmo?"
    return out

def apply(p: Params, kind: str, value: float) -> Params:
    low, high = LIMITS.get(kind, (1, 0))
    if not low <= value <= high:
        raise ValueError("Alteração inválida.")
    return replace(p, phase=value) if kind == "phase" else replace(p, **{kind: getattr(p, kind) * value})

def compare(before: Result, after: Result) -> tuple[float, float | None]:
    a, b = before.amplitude, after.amplitude
    tiny = 1e-6 * (before.params.a1 + before.params.a2)
    return b - a, 100 * (b - a) / a if a > tiny else None

def frequency_error(f: float) -> str | None:
    if math.isclose(f * 4, round(f * 4), abs_tol=1e-9):
        return None
    return "Use um múltiplo de 0,25, como 0,50 ou 0,75, para a animação terminar onde começou."

def kind(s: Result) -> str:
    a, b, c = s.params.a1, s.params.a2, s.amplitude
    if a == 0 and b == 0:
        return "none"
    if a == 0 or b == 0:
        return "single"

    def near(value):
        return abs(c - value) <= 1e-6 * (a + b)

    if near(a + b):
        return "constructive"
    if near(abs(a - b)):
        return "destructive_total" if near(0) else "destructive"
    return "partial_up" if c > max(a, b) and not near(max(a, b)) else "partial_down"

PLAIN = {
    "none": "As duas alturas são zero, então não há onda.",
    "single": "Há uma onda só, então a soma é igual a ela.",
    "constructive": "As duas sobem e descem juntas. Elas se reforçam o máximo possível.",
    "destructive_total": "Quando uma sobe, a outra desce o mesmo tanto. Elas se cancelam por completo.",
    "destructive": "Quando uma sobe, a outra desce. Elas se cancelam o máximo possível, mas sobra uma parte, "
                   "porque uma é mais alta que a outra.",
    "partial_up": "Elas estão um pouco fora de ritmo. A soma fica mais alta que cada uma, mas não chega ao máximo.",
    "partial_down": "Elas estão bem fora de ritmo. A soma não fica mais alta que a maior das duas.",
}
SCIENCE = {
    "none": "Com A₁ = A₂ = 0, não há perturbação.",
    "single": "Com uma única amplitude não nula, não há interferência.",
    "constructive": "Interferência construtiva total: A = A₁ + A₂.",
    "destructive_total": "Interferência destrutiva total: A = 0.",
    "destructive": "Interferência destrutiva máxima para essas amplitudes: A = |A₁ − A₂|.",
    "partial_up": "Interferência parcialmente construtiva: A supera a maior das amplitudes.",
    "partial_down": "Interferência em que A não supera a maior das amplitudes.",
}

def explain(s: Result) -> list[str]:
    out = [PLAIN[kind(s)]]
    if kind(s) != "none":
        out.append(f"A altura da soma é {decimal(s.amplitude, 2)} m. Cada oscilação leva {decimal(s.period, 2)} s, "
                   f"e as ondas avançam {decimal(s.speed, 2)} m por segundo.")
    return out

def interpret(s: Result) -> list[Finding]:
    out = [Finding(kind(s), SCIENCE[kind(s)])]
    if kind(s) != "none":
        out.append(Finding("numbers", f"A = {decimal(s.amplitude, 2)} m, período 1/f = {decimal(s.period, 2)} s "
                           f"e velocidade λf = {decimal(s.speed, 2)} m/s."))
    return out
