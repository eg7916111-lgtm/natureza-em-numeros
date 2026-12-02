"""Movimento retilíneo com aceleração constante."""
from dataclasses import dataclass
import numpy as np
from models.checks import check

POINTS = 501

@dataclass(frozen=True)
class Params:
    s0: float
    v0: float
    a: float
    duration: float

@dataclass(frozen=True)
class Result:
    params: Params
    t: np.ndarray
    s: np.ndarray
    v: np.ndarray
    acc: np.ndarray

    @property
    def stop_time(self) -> float | None:
        p = self.params
        if p.a == 0 or p.v0 == 0:
            return None
        time = -p.v0 / p.a
        return time if 0 < time <= p.duration * (1 + 1e-9) else None

    @property
    def stops_at_end(self) -> bool:
        t = self.stop_time
        return t is not None and abs(t - self.params.duration) <= 1e-9 * self.params.duration

    @property
    def turns(self) -> bool:
        return self.stop_time is not None and not self.stops_at_end

    @property
    def displacement(self) -> float:
        p = self.params
        return p.v0 * p.duration + p.a * p.duration ** 2 / 2

    @property
    def distance(self) -> float:
        p, t = self.params, self.stop_time
        if t is None:
            return abs(self.displacement)
        first = p.v0 * t + p.a * t ** 2 / 2
        return abs(first) + abs(self.displacement - first)

def simulate(p: Params) -> Result:
    check(p, positive=("duration",))
    t = np.linspace(0, p.duration, POINTS)
    return Result(p, t, p.s0 + p.v0 * t + p.a * t ** 2 / 2, p.v0 + p.a * t, np.full(POINTS, float(p.a)))
