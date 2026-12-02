"""Explicações, interpretação e alterações das sequências do tipo Fibonacci."""
from dataclasses import replace
from models.fibonacci import PHI, Params, Result
from services.formatting import decimal, fmt
from services.interpretation import Finding

PRESETS = {
    "Fibonacci": Params(0, 1, 12),
    "Sequência de Lucas": Params(2, 1, 12),
    "Começo qualquer": Params(3, 8, 12),
    "Poucos termos": Params(0, 1, 5),
}
QUESTIONS = {
    "terms": "E se a sequência fosse mais longa?",
    "second": "E se o segundo número fosse outro?",
    "angle": "E se as sementes girassem em outro ângulo?",
}

def apply(p: Params, kind: str, value: float) -> Params:
    if kind == "terms" and 0 <= value <= 20:
        return replace(p, terms=p.terms + int(value))
    if kind == "second" and 0 <= value <= 50:
        return replace(p, second=int(value))
    raise ValueError("Alteração inválida.")

def zero(s: Result) -> bool:
    return not any(s.values)

def explain(s: Result) -> list[str]:
    shown = ", ".join(decimal(v, 0) for v in s.values[:12]) + ("..." if len(s.values) > 12 else "")
    if zero(s):
        return ["Começando com dois zeros, todos os números são zero."]
    out = [f"Cada número é a soma dos dois anteriores: {shown}."]
    if s.last_ratio is not None:
        gap = abs(s.last_ratio - PHI)
        out.append(f"O último número é {decimal(s.last_ratio, 4)} vezes o anterior. " + (
            "Esse valor já está muito perto do número de ouro, 1,6180." if gap < 1e-3 else
            "Com mais números, esse valor se aproxima do número de ouro, 1,6180."))
    out.append("Essa sequência aparece em algumas plantas, mas não em todos os seres vivos." if s.is_fibonacci else
               "Mesmo com outro começo, a divisão de um número pelo anterior se aproxima do mesmo valor.")
    return out

def interpret(s: Result) -> list[Finding]:
    if zero(s):
        return [Finding("zero", "Com F(0) = F(1) = 0, a sequência é nula e as razões não são definidas.")]
    out = [Finding("last", f"O último termo é {fmt(s.values[-1], 0)}.")]
    if s.last_ratio is not None:
        out.append(Finding("ratio", f"A última razão é {decimal(s.last_ratio, 8)}, e |razão − φ| = "
                           f"{fmt(abs(s.last_ratio - PHI), 2)}."))
    out.append(Finding("limit", f"As razões tendem a φ = (1 + √5)/2 ≈ {decimal(PHI, 8)} para todo começo não nulo com "
                       "termos não negativos."))
    return out
