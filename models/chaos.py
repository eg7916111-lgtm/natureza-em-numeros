"""Mapa logístico x(n+1) = r x(n) (1 − x(n))."""
from dataclasses import dataclass
import math
import numpy as np
from models.checks import check
from models.errors import InvalidParameter

SHIFT = 1e-5
TRANSIENT, SAMPLE, MAX_PERIOD, TOLERANCE = 5000, 2000, 64, 1e-7

@dataclass(frozen=True)
class Params:
    r: float
    x0: float
    steps: float

@dataclass(frozen=True)
class Result:
    params: Params
    n: np.ndarray
    x: np.ndarray
    near: np.ndarray       # mesma regra, início deslocado em SHIFT
    period: int | None     # período detectado no regime, até MAX_PERIOD
    attractor: np.ndarray  # valores do ciclo detectado, em ordem crescente
    lyapunov: float

    @property
    def behavior(self) -> str:
        if self.period == 1:
            return "extinct" if self.attractor[0] < 1e-6 else "stable"
        if self.period:
            return "periodic"
        return "chaotic" if self.lyapunov > 0.01 else "unclear"

    @property
    def separation(self) -> np.ndarray:
        return np.abs(self.x - self.near)

    @property
    def diverged_at(self) -> int | None:
        """Primeiro passo em que as duas sequências diferem mais de 0,1."""
        far = np.nonzero(self.separation > 0.1)[0]
        return int(far[0]) if len(far) else None

def orbit(r: float, x0: float, steps: int) -> np.ndarray:
    out = np.empty(steps + 1)
    out[0] = x0
    for i in range(steps):
        out[i + 1] = r * out[i] * (1 - out[i])
    return out

def simulate(p: Params) -> Result:
    check(p, positive=("steps",), non_negative=("r", "x0"))
    if p.r > 4:
        raise InvalidParameter("r", "Para r maior que 4, a sequência pode sair do intervalo de 0 a 1.")
    if p.x0 > 1:
        raise InvalidParameter("x0", "O valor inicial deve estar entre 0 e 1.")
    if p.steps != int(p.steps):
        raise InvalidParameter("steps", "Informe um número inteiro.")
    steps = int(p.steps)
    x = orbit(p.r, p.x0, steps)
    other = p.x0 + SHIFT if p.x0 + SHIFT <= 1 else p.x0 - SHIFT
    tail = orbit(p.r, orbit(p.r, p.x0, TRANSIENT)[-1], SAMPLE)
    period = next((k for k in range(1, MAX_PERIOD + 1) if np.max(np.abs(tail[k:] - tail[:-k])) < TOLERANCE), None)
    slopes = np.abs(p.r * (1 - 2 * tail[:-1]))
    lyapunov = float(np.mean(np.log(np.maximum(slopes, 1e-300))))
    return Result(p, np.arange(steps + 1), x, orbit(p.r, other, steps), period,
                  np.sort(tail[-period:]) if period else np.array([]), lyapunov)

def bifurcation(low: float = 2.5, high: float = 4.0, columns: int = 600, rows: int = 300):
    """Contagem de visitas: para cada r, quantas vezes cada faixa de x é visitada depois do transiente."""
    r = np.linspace(low, high, columns)
    x = np.full(columns, 0.4)
    for _ in range(1000):
        x = r * x * (1 - x)
    counts = np.zeros((rows, columns))
    index = np.arange(columns)
    for _ in range(600):
        x = r * x * (1 - x)
        counts[np.clip((x * rows).astype(int), 0, rows - 1), index] += 1
    return r, (np.arange(rows) + 0.5) / rows, counts
