from dataclasses import dataclass
import pandas as pd
from models.population import Result

LIMIT = 4

class ScenarioError(ValueError):
    pass

@dataclass(frozen=True)
class Scenario:
    name: str
    result: Result

def add_scenario(items: list[Scenario], name: str, result: Result) -> list[Scenario]:
    name = name.strip()
    if not name:
        raise ScenarioError("Dê um nome ao cenário.")
    if name.casefold() in {s.name.casefold() for s in items}:
        raise ScenarioError("Já existe um cenário com esse nome.")
    if len(items) >= LIMIT:
        raise ScenarioError("O limite é de quatro cenários. Remova um para salvar outro.")
    return [*items, Scenario(name, result)]

def remove_scenario(items: list[Scenario], name: str) -> list[Scenario]:
    return [s for s in items if s.name != name]

def table(items: list[Scenario]) -> pd.DataFrame:
    return pd.DataFrame([{
        "Cenário": s.name, "N₀": s.result.params.n0, "r (1/dia)": s.result.params.r,
        "K": s.result.params.k, "T (dias)": s.result.params.duration,
        "N(T) exponencial": s.result.exp_n[-1],
        "N(T) logístico": None if s.result.log_n is None else s.result.log_n[-1],
    } for s in items])
