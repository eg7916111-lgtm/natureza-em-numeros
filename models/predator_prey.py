"""Modelo de Lotka-Volterra, integrado em logaritmos para preservar a positividade."""
from dataclasses import dataclass, fields
import math
import numpy as np
from scipy.integrate import solve_ivp
from models.errors import InvalidParameter, ModelError

POINTS = 1001

@dataclass(frozen=True)
class Params:
    alpha: float
    beta: float
    delta: float
    gamma: float
    x0: float
    y0: float
    duration: float

@dataclass(frozen=True)
class Result:
    params: Params
    t: np.ndarray
    x: np.ndarray
    y: np.ndarray
    peaks_x: np.ndarray
    peaks_y: np.ndarray

    @property
    def equilibrium(self) -> tuple[float, float]:
        p = self.params
        return p.gamma / p.delta, p.alpha / p.beta

    @property
    def at_equilibrium(self) -> bool:
        ex, ey = self.equilibrium
        return math.isclose(self.params.x0, ex, rel_tol=1e-6) and math.isclose(self.params.y0, ey, rel_tol=1e-6)

    @property
    def period(self) -> float | None:
        return float(np.diff(self.peaks_x).mean()) if len(self.peaks_x) >= 2 else None

    @property
    def linear_period(self) -> float:
        return 2 * math.pi / math.sqrt(self.params.alpha * self.params.gamma)

    @property
    def lag(self) -> float | None:
        gaps = [self.peaks_y[self.peaks_y > t][0] - t for t in self.peaks_x if (self.peaks_y > t).any()]
        return float(np.mean(gaps)) if gaps else None

def validate(p: Params) -> None:
    for field in fields(p):
        value = getattr(p, field.name)
        if not math.isfinite(value):
            raise InvalidParameter(field.name, "Informe um número finito.")
        if value <= 0:
            raise InvalidParameter(field.name, "O valor deve ser maior que zero.")

def simulate(p: Params) -> Result:
    validate(p)

    def rhs(t, w):
        return [p.alpha - p.beta * np.exp(w[1]), p.delta * np.exp(w[0]) - p.gamma]

    def peak_x(t, w):
        return p.alpha - p.beta * np.exp(w[1])

    def peak_y(t, w):
        return p.delta * np.exp(w[0]) - p.gamma

    peak_x.direction = peak_y.direction = -1
    t = np.linspace(0, p.duration, POINTS)
    with np.errstate(all="ignore"):
        s = solve_ivp(rhs, (0, p.duration), np.log([p.x0, p.y0]), method="DOP853", t_eval=t,
                      rtol=1e-10, atol=1e-10, events=(peak_x, peak_y))
        if not s.success or s.y.shape[1] != POINTS:
            raise ModelError("O cálculo não pôde ser concluído com estes valores.")
        x, y = np.exp(s.y)
    if not (np.isfinite(x).all() and np.isfinite(y).all()):
        raise ModelError("O resultado excede a representação numérica.")
    result = Result(p, t, x, y, *(np.array([e for e in events if e > 0]) for events in s.t_events))
    if result.at_equilibrium:
        return Result(p, t, np.full(POINTS, p.x0), np.full(POINTS, p.y0), np.array([]), np.array([]))
    return result
