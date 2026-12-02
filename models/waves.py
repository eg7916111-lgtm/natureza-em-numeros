"""Superposição de duas ondas harmônicas de mesma frequência, comprimento e sentido."""
from dataclasses import dataclass
import math
import numpy as np
from models.checks import check

LENGTH, POINTS, SECONDS, STEP = 10.0, 401, 4.0, 0.05
TIMES = np.arange(round(SECONDS / STEP) + 1) * STEP

@dataclass(frozen=True)
class Params:
    a1: float
    a2: float
    f: float
    wavelength: float
    phase: float  # graus

@dataclass(frozen=True)
class Result:
    params: Params
    x: np.ndarray

    def at(self, t: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        p = self.params
        arg = 2 * math.pi * (self.x / p.wavelength - p.f * t)
        y1, y2 = p.a1 * np.sin(arg), p.a2 * np.sin(arg + math.radians(p.phase))
        return y1, y2, y1 + y2

    @property
    def amplitude(self) -> float:
        return amplitude(self.params, self.params.phase)

    @property
    def period(self) -> float:
        return 1 / self.params.f

    @property
    def speed(self) -> float:
        return self.params.wavelength * self.params.f

def amplitude(p: Params, phase: float) -> float:
    return math.sqrt(max(0.0, p.a1 ** 2 + p.a2 ** 2 + 2 * p.a1 * p.a2 * math.cos(math.radians(phase))))

def simulate(p: Params) -> Result:
    check(p, positive=("f", "wavelength"), non_negative=("a1", "a2"))
    return Result(p, np.linspace(0, LENGTH, POINTS))
