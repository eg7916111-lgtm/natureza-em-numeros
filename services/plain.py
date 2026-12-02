"""Explicações em linguagem comum, sempre calculadas a partir do resultado."""
import math
from models.population import Params, Result
from services.formatting import fmt

PRESETS = {
    "Pouca comida": Params(50, 0.2, 300, 30),
    "Muita comida": Params(50, 0.2, 5000, 40),
    "Animais demais": Params(1500, 0.2, 1000, 30),
    "Mais mortes que nascimentos": Params(50, -0.1, 1000, 30),
}

def number(value: float) -> str:
    if value < 1:
        return "menos de 1"
    text = fmt(value, 0)
    return text if value >= 10 or value == int(value) else f"cerca de {text}"

def explain(s: Result) -> list[str]:
    p = s.params
    if p.r == 0:
        return [f"A população não mudou: continuou com {number(p.n0)} animais, "
                "porque os nascimentos compensaram as mortes."]
    if p.r < 0:
        return [f"O número de animais diminuiu de {number(p.n0)} para {number(s.exp_n[-1])}, "
                "porque houve mais mortes do que nascimentos."]
    end, limit = s.log_n[-1], number(p.k)
    if p.n0 == p.k:
        out = [f"Com comida limitada, a população não mudou: ela já estava em {limit} animais, "
               "o máximo que o ambiente sustenta."]
    elif p.n0 > p.k:
        out = [f"Havia animais demais. A população diminuiu até se aproximar de {limit}, o máximo que o "
               f"ambiente sustenta: passou de {number(p.n0)} para {number(end)}."]
        if end > 1.05 * p.k:
            out = [f"Havia animais demais. A população diminuiu de {number(p.n0)} para {number(end)}, "
                   f"mas ainda não chegou perto de {limit}, o máximo que o ambiente sustenta."]
    else:
        turn = math.log((p.k - p.n0) / p.n0) / p.r
        if p.n0 >= p.k / 2:
            how = "cada vez mais devagar, porque a comida já era disputada"
        elif turn <= p.duration:
            how = (f"cada vez mais depressa até por volta do dia {fmt(turn, 0)} e depois desacelerou, "
                   "porque a comida passou a ser disputada")
        else:
            how = "cada vez mais depressa até o fim, porque ainda havia comida de sobra"
        out = [f"Com comida limitada, a população foi de {number(p.n0)} para {number(end)} animais. "
               f"Ela cresceu {how}."]
        if end >= 0.95 * p.k:
            out.append(f"No fim, praticamente chegou ao máximo que o ambiente sustenta: {limit} animais.")
    out.append(f"Se a comida nunca acabasse, seriam {number(s.exp_n[-1])} animais no fim.")
    return out

def rate_help(r: float) -> str:
    if r == 0:
        return "Com este valor, o número de animais não muda."
    return (f"Com este valor e comida de sobra, 100 animais viram {fmt(100 * math.exp(r), 0)} "
            "depois de um dia.")
