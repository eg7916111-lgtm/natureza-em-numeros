"""Modelo SIR em população fechada."""
from dataclasses import dataclass, fields
import math
import numpy as np
from scipy.integrate import solve_ivp
from models.errors import InvalidParameter, ModelError

POINTS = 1001

@dataclass(frozen=True)
class Params:
    n: float
    i0: float
    r0: float  # recuperados iniciais, R(0)
    beta: float
    gamma: float
    duration: float

@dataclass(frozen=True)
class Result:
    params: Params
    t: np.ndarray
    s: np.ndarray
    i: np.ndarray
    r: np.ndarray
    peak_time: float | None
    peak_value: float | None

    @property
    def incidence(self) -> np.ndarray:
        return self.params.beta * self.s * self.i / self.params.n

    @property
    def basic(self) -> float:
        return self.params.beta / self.params.gamma

    @property
    def effective(self) -> float:
        return self.basic * (self.params.n - self.params.i0 - self.params.r0) / self.params.n

    @property
    def infected(self) -> float:
        return float(self.params.i0 + self.s[0] - self.s[-1])

    @property
    def largest(self) -> float:
        return float(self.i.max()) if self.peak_value is None else self.peak_value

def validate(p: Params) -> None:
    for field in fields(p):
        value = getattr(p, field.name)
        if not math.isfinite(value):
            raise InvalidParameter(field.name, "Informe um número finito.")
        if field.name in ("r0", "beta"):
            if value < 0:
                raise InvalidParameter(field.name, "O valor não pode ser negativo.")
        elif value <= 0:
            raise InvalidParameter(field.name, "O valor deve ser maior que zero.")
    if p.i0 + p.r0 > p.n:
        raise InvalidParameter("r0", "Doentes e recuperados, somados, não podem passar do total de pessoas.")

def simulate(p: Params) -> Result:
    validate(p)
    s0 = p.n - p.i0 - p.r0

    def rhs(t, w):
        new = p.beta * w[0] * w[1] / p.n
        return [-new, new - p.gamma * w[1]]

    def peak(t, w):
        return p.beta * w[0] / p.n - p.gamma

    peak.direction = -1
    t = np.linspace(0, p.duration, POINTS)
    out = solve_ivp(rhs, (0, p.duration), [s0, p.i0], method="DOP853", t_eval=t,
                    rtol=1e-10, atol=1e-10, events=peak)
    if not out.success or out.y.shape[1] != POINTS or not np.isfinite(out.y).all():
        raise ModelError("O cálculo não pôde ser concluído com estes valores.")
    s, i = out.y
    series = [s, i, p.n - s - i]
    if min(a.min() for a in series) < -max(1e-9 * p.n, 1e-6):
        raise ModelError("O cálculo produziu um valor negativo e foi descartado.")
    s, i, r = (np.maximum(a, 0) for a in series)
    time = value = None
    if p.beta * s0 / p.n / p.gamma > 1 and len(out.t_events[0]):
        time, value = float(out.t_events[0][0]), float(out.y_events[0][0][1])
    return Result(p, t, s, i, r, time, value)
