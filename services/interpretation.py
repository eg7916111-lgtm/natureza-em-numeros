from dataclasses import dataclass
import math
from models.population import Result
from services.formatting import fmt

@dataclass(frozen=True)
class Finding:
    key: str
    text: str

def interpret(s: Result) -> list[Finding]:
    p, out = s.params, []
    add = lambda key, text: out.append(Finding(key, text))
    if p.r == 0:
        add("constant", f"Com r = 0, a população permanece em {fmt(p.n0)} indivíduos.")
        return out
    if p.r < 0:
        add("half_life", f"No modelo exponencial, a população se reduz à metade a cada "
            f"{fmt(math.log(2) / -p.r)} dias.")
        return out
    add("doubling", f"No modelo exponencial, a população dobra a cada {fmt(math.log(2) / p.r)} dias.")
    if p.n0 < p.k / 2:
        at = math.log((p.k - p.n0) / p.n0) / p.r
        if at <= p.duration:
            add("inflection", f"No modelo logístico, a população atinge K/2 em t = {fmt(at)} dias, "
                "instante em que a curva muda de concavidade.")
            add("max_rate", f"Nesse instante, o crescimento é máximo e vale rK/4 = "
                f"{fmt(p.r * p.k / 4)} indivíduos por dia.")
        else:
            add("inflection_later", f"A inflexão ocorreria em t = {fmt(at)} dias, depois do período simulado.")
    elif p.n0 < p.k:
        add("slowing", "Como N₀ já alcança pelo menos K/2, o crescimento logístico é máximo "
            "no instante inicial e desacelera até se aproximar de K.")
    elif p.n0 == p.k:
        add("equilibrium", "Como N₀ = K, a população logística permanece em equilíbrio.")
    else:
        add("above", "Como N₀ supera K, a população logística diminui em direção à capacidade de suporte.")
    last_log, last_exp = s.log_n[-1], s.exp_n[-1]
    add("capacity", f"Ao final, a população logística corresponde a {fmt(100 * last_log / p.k)}% de K.")
    gap = last_exp - last_log
    add("gap", f"Ao final, o exponencial supera o logístico em {fmt(gap)} indivíduos, "
        f"ou {fmt(100 * gap / last_log)}% do valor logístico.")
    return out
