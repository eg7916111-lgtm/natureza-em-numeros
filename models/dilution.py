"""Diluição e mistura de soluções do mesmo soluto, sem reação."""
from dataclasses import dataclass
import numpy as np
from models.checks import check

POINTS = 301

@dataclass(frozen=True)
class Params:
    c1: float  # mol/L
    v1: float  # mL
    c2: float  # mol/L da solução acrescentada (0 = água)
    v2: float  # mL acrescentados

@dataclass(frozen=True)
class Result:
    params: Params
    added: np.ndarray

    def concentration(self, added):
        p = self.params
        return (p.c1 * p.v1 + p.c2 * added) / (p.v1 + added)

    @property
    def curve(self) -> np.ndarray:
        return self.concentration(self.added)

    @property
    def volume(self) -> float:
        return self.params.v1 + self.params.v2

    @property
    def final(self) -> float:
        return float(self.concentration(self.params.v2))

    @property
    def moles(self) -> float:
        """Quantidade total de soluto, em mmol."""
        p = self.params
        return p.c1 * p.v1 + p.c2 * p.v2

def simulate(p: Params) -> Result:
    check(p, positive=("v1",), non_negative=("c1", "c2", "v2"))
    return Result(p, np.linspace(0, max(2 * p.v2, p.v1), POINTS))
