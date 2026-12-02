from dataclasses import dataclass
import numpy as np
from models.population import Result

@dataclass(frozen=True)
class Limits:
    n: float | None
    rate: float | None
    n_clipped: bool
    rate_clipped: bool

def linear_limits(s: Result) -> Limits:
    if s.params.r <= 0:
        return Limits(None, None, False, False)
    n = 1.5 * max(s.params.k, s.params.n0)
    peak = float(np.max(np.abs(s.log_rate)))
    rate = 1.5 * peak if peak > 1e-9 else None
    return Limits(n, rate, bool(s.exp_n.max() > n),
                  rate is not None and bool(s.exp_rate.max() > rate))
