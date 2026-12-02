"""Explicações, interpretação e alterações da transferência de calor."""
from dataclasses import replace
from models.heat import Params, Result
from services.formatting import decimal
from services.interpretation import Finding

PRESETS = {
    "Café na mesa": Params(90, 25, 0.05, 60),
    "Café em garrafa térmica": Params(90, 25, 0.005, 60),
    "Suco gelado": Params(5, 25, 0.04, 60),
    "Já na temperatura do ambiente": Params(25, 25, 0.05, 60),
}
QUESTIONS = {
    "ta": "E se o ambiente fosse mais quente ou mais frio?",
    "t0": "E se ele começasse mais quente ou mais frio?",
    "k": "E se ele trocasse calor em outro ritmo?",
}
LIMITS = {"ta": (-20, 20), "t0": (-20, 20), "k": (0.5, 2)}

def apply(p: Params, kind: str, value: float) -> Params:
    low, high = LIMITS.get(kind, (1, 0))
    if not low <= value <= high:
        raise ValueError("Alteração inválida.")
    old = getattr(p, kind)
    return replace(p, **{kind: old * value if kind == "k" else old + value})

def compare(before: Result, after: Result) -> float:
    return after.final - before.final

def _phase(s: Result) -> str:
    values = " e ".join(f"{decimal(v, 0)} °C" for v in s.crossed)
    return (f"e o objeto contém água, ela pode congelar, derreter ou ferver ao passar por {values}. "
            "Este modelo não representa essas mudanças.")

def explain(s: Result) -> list[str]:
    p = s.params
    if s.gap == 0:
        return [f"A temperatura não mudou: o objeto já estava a {decimal(p.t0)} °C, como o ambiente."]
    verb = "esfriou" if s.gap > 0 else "esquentou"
    out = [f"O objeto {verb} de {decimal(p.t0)} °C para {decimal(s.final)} °C. "
           "A mudança é mais rápida no começo e mais lenta depois.",
           f"A cada {decimal(s.half)} minutos, a diferença entre ele e o ambiente cai pela metade."]
    if s.near is None:
        out.append("Ele já começou a no máximo 1 °C da temperatura do ambiente.")
    elif s.near <= p.duration:
        out.append(f"Aos {decimal(s.near, 0)} minutos, ele já estava a 1 °C do ambiente.")
    else:
        out.append(f"Ele só ficaria a 1 °C do ambiente aos {decimal(s.near, 0)} minutos, depois do fim da simulação.")
    if s.crossed:
        out.append("Atenção: s" + _phase(s))
    return out

def interpret(s: Result) -> list[Finding]:
    p = s.params
    if s.gap == 0:
        return [Finding("constant", "Com T₀ = Tₐ, a temperatura é constante.")]
    out = [Finding("cooling" if s.gap > 0 else "heating",
                   f"T(0) = {decimal(p.t0, 2)} °C e T = {decimal(s.final, 2)} °C ao fim do período."),
           Finding("half", "O tempo para a diferença |T − Tₐ| cair à metade é ln 2/k = "
                   f"{decimal(s.half, 2)} min.")]
    if s.near is None:
        out.append(Finding("near_start", "A diferença inicial já é de no máximo 1 °C."))
    elif s.near <= p.duration:
        out.append(Finding("near", f"A diferença chega a 1 °C em t = ln|T₀ − Tₐ|/k = {decimal(s.near, 2)} min."))
    else:
        out.append(Finding("near_later", f"A diferença só chegaria a 1 °C em t = {decimal(s.near, 2)} min, "
                           "após o período."))
    if s.crossed:
        out.append(Finding("phase", "S" + _phase(s)))
    return out
