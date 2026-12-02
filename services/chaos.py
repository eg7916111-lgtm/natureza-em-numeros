"""Explicações, interpretação e alterações do mapa logístico."""
from dataclasses import replace
from models.chaos import SHIFT, Params, Result
from services.formatting import decimal, fmt
from services.interpretation import Finding

PRESETS = {
    "Estável": Params(2.8, 0.2, 60),
    "Vai e volta": Params(3.2, 0.2, 60),
    "Quatro valores": Params(3.5, 0.2, 60),
    "Caos": Params(3.9, 0.2, 60),
}
QUESTIONS = {
    "r": "E se o ritmo r mudasse um pouco?",
    "x0": "E se o começo fosse um pouco diferente?",
}
LIMITS = {"r": (-0.2, 0.2), "x0": (-0.01, 0.01)}

def apply(p: Params, kind: str, value: float) -> Params:
    low, high = LIMITS.get(kind, (1, 0))
    if not low <= value <= high:
        raise ValueError("Alteração inválida.")
    top = 4 if kind == "r" else 1
    return replace(p, **{kind: min(top, max(0, getattr(p, kind) + value))})

def compare(before: Result, after: Result) -> float:
    return float(abs(after.x - before.x).max())

def explain(s: Result) -> list[str]:
    b = s.behavior
    first = {
        "extinct": "Os valores caem até zero: a população desaparece.",
        "stable": f"Os valores se acalmam e param em {decimal(s.attractor[0], 3) if s.period == 1 else ''}.",
        "periodic": f"Os valores entram em um ciclo que se repete a cada {s.period} passos.",
        "chaotic": "Os valores não se repetem nem se acalmam. Isso é caos: a regra é simples e fixa, mas o resultado é "
                   "muito difícil de prever.",
        "unclear": "Os valores ainda não se acalmaram nem mostraram um ciclo claro. Aqui, o cálculo não consegue "
                   "dizer qual é o comportamento.",
    }[b]
    out = [first]
    if s.diverged_at is not None:
        out.append(f"Um começo só {decimal(SHIFT, 5)} diferente dá um resultado visivelmente diferente a partir do "
                   f"passo {s.diverged_at}.")
    elif b == "chaotic":
        out.append("Um começo um pouquinho diferente ainda não se separou, porque há poucos passos. Aumente o número de passos.")
    else:
        out.append("Um começo um pouquinho diferente dá praticamente o mesmo resultado.")
    return out

def interpret(s: Result) -> list[Finding]:
    p, b = s.params, s.behavior
    texts = {
        "extinct": "O regime é o ponto fixo x* = 0.",
        "stable": f"O regime é um ponto fixo. A previsão 1 − 1/r é {fmt(1 - 1 / p.r, 6) if p.r > 0 else ''}, e o valor "
                  f"calculado, {fmt(float(s.attractor[0]), 6) if s.period == 1 else ''}.",
        "periodic": f"O regime é um ciclo de período {s.period}: {', '.join(decimal(v, 4) for v in s.attractor[:8])}"
                    f"{'...' if len(s.attractor) > 8 else ''}.",
        "chaotic": "Não foi detectado período de até 64, e o expoente de Lyapunov é positivo, o que indica caos.",
        "unclear": "Não foi detectado período de até 64, e o expoente de Lyapunov é próximo de zero ou negativo. O regime "
                   "não foi classificado.",
    }
    out = [Finding(b, texts[b]), Finding("lyapunov", f"Expoente de Lyapunov estimado: {decimal(max(s.lyapunov, -50), 4)}."
                                         + (" Valor truncado em −50." if s.lyapunov < -50 else ""))]
    if s.diverged_at is not None:
        out.append(Finding("sensitive", f"Com x₀ deslocado em 10⁻⁵, a diferença supera 0,1 no passo {s.diverged_at}. O sistema "
                           "é determinístico, mas sua previsão exige conhecer x₀ com precisão cada vez maior."
                           if b == "chaotic" else
                           f"Com x₀ deslocado em 10⁻⁵, a diferença supera 0,1 no passo {s.diverged_at}."))
    return out
