"""Modelos exponencial e logístico de crescimento populacional."""
from dataclasses import dataclass
import math
import numpy as np
from models.errors import InvalidParameter, ModelError

POINTS = 501

@dataclass(frozen=True)
class Params:
    n0: float
    r: float
    k: float
    duration: float

@dataclass(frozen=True)
class Result:
    params: Params
    t: np.ndarray
    exp_n: np.ndarray
    exp_rate: np.ndarray
    log_n: np.ndarray | None
    log_rate: np.ndarray | None

def validate(p: Params) -> None:
    for field in ("n0", "r", "k", "duration"):
        value = getattr(p, field)
        if not math.isfinite(value):
            raise InvalidParameter(field, "Informe um número finito.")
        if field != "r" and value <= 0:
            raise InvalidParameter(field, "O valor deve ser maior que zero.")

def simulate(p: Params) -> Result:
    validate(p)
    t = np.linspace(0, p.duration, POINTS)
    try:
        with np.errstate(over="raise", invalid="raise", under="ignore"):
            exp_n = p.n0 * np.exp(p.r * t)
            exp_rate = p.r * exp_n
            log_n = log_rate = None
            if p.r >= 0:
                log_n = p.k / (1 + (p.k - p.n0) / p.n0 * np.exp(-p.r * t))
                log_rate = p.r * log_n * (1 - log_n / p.k)
    except FloatingPointError as error:
        raise ModelError("O resultado excede a representação numérica. "
                         "Reduza a taxa de crescimento ou a duração.") from error
    return Result(p, t, exp_n, exp_rate, log_n, log_rate)
