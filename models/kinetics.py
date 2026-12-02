"""Cinética de primeira ordem, A → B."""
from dataclasses import dataclass
import math
import numpy as np
from models.checks import check

POINTS = 501

@dataclass(frozen=True)
class Params:
    a0: float        # mol/L
    k: float         # 1/min
    duration: float  # min

@dataclass(frozen=True)
class Result:
    params: Params
    t: np.ndarray
    a: np.ndarray

    @property
    def b(self) -> np.ndarray:
        return self.params.a0 - self.a

    @property
    def rate(self) -> np.ndarray:
        return self.params.k * self.a

    @property
    def half(self) -> float:
        return math.log(2) / self.params.k

    @property
    def converted(self) -> float:
        return float(100 * (1 - self.a[-1] / self.params.a0))

def simulate(p: Params) -> Result:
    check(p, positive=("a0", "k", "duration"))
    t = np.linspace(0, p.duration, POINTS)
    return Result(p, t, p.a0 * np.exp(-p.k * t))
