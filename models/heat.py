"""Lei de resfriamento de Newton."""
from dataclasses import dataclass
import math
import numpy as np
from models.checks import check
from models.errors import InvalidParameter

POINTS, ABSOLUTE_ZERO = 501, -273.15

@dataclass(frozen=True)
class Params:
    t0: float
    ta: float
    k: float
    duration: float

@dataclass(frozen=True)
class Result:
    params: Params
    t: np.ndarray
    temp: np.ndarray

    @property
    def gap(self) -> float:
        return self.params.t0 - self.params.ta

    @property
    def rate(self) -> np.ndarray:
        return -self.params.k * (self.temp - self.params.ta)

    @property
    def final(self) -> float:
        return float(self.temp[-1])

    @property
    def half(self) -> float:
        return math.log(2) / self.params.k

    @property
    def near(self) -> float | None:
        return math.log(abs(self.gap)) / self.params.k if abs(self.gap) > 1 else None

    @property
    def crossed(self) -> list[float]:
        low, high = sorted((self.params.t0, self.final))
        return [value for value in (0.0, 100.0) if low < value < high]

def simulate(p: Params) -> Result:
    check(p, positive=("k", "duration"))
    for name in ("t0", "ta"):
        if getattr(p, name) < ABSOLUTE_ZERO:
            raise InvalidParameter(name, "A temperatura não pode ser menor que −273,15 °C.")
    t = np.linspace(0, p.duration, POINTS)
    return Result(p, t, p.ta + (p.t0 - p.ta) * np.exp(-p.k * t))
