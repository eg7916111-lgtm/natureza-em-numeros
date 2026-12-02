"""Sequências do tipo Fibonacci e espiral de sementes."""
from dataclasses import dataclass
import math
import numpy as np
from models.checks import check
from models.errors import InvalidParameter

PHI = (1 + math.sqrt(5)) / 2
GOLDEN_ANGLE = 360 * (1 - 1 / PHI)

@dataclass(frozen=True)
class Params:
    first: float
    second: float
    terms: float

@dataclass(frozen=True)
class Result:
    params: Params
    values: list

    @property
    def is_fibonacci(self) -> bool:
        return self.values[:2] == [0, 1]

    @property
    def ratios(self) -> list[tuple[int, float]]:
        """Razão entre cada termo e o anterior, com o índice do termo, quando o anterior não é zero."""
        v = self.values
        return [(n, v[n] / v[n - 1]) for n in range(1, len(v)) if v[n - 1] != 0]

    @property
    def last_ratio(self) -> float | None:
        return self.ratios[-1][1] if self.ratios else None

    def squares(self, limit: int = 10) -> list[tuple[float, float, float]]:
        """Quadrados (x, y, lado) da construção de Fibonacci, um encostado no retângulo anterior."""
        sides = [v for v in self.values if v > 0][:limit]
        out, (left, bottom, right, top) = [], (0, 0, 0, 0)
        for i, side in enumerate(sides):
            if i == 0:
                x, y = 0, 0
            else:
                x, y = ((right, bottom), (left, top), (left - side, bottom), (left, bottom - side))[(i - 1) % 4]
            out.append((x, y, side))
            left, bottom = min(left, x), min(bottom, y)
            right, top = max(right, x + side), max(top, y + side)
        return out

def seeds(angle: float, count: int = 400) -> tuple[np.ndarray, np.ndarray]:
    """Posições das sementes: raio √n e giro constante entre sementes seguidas."""
    n = np.arange(count)
    theta = np.radians(angle) * n
    return np.sqrt(n) * np.cos(theta), np.sqrt(n) * np.sin(theta)

def simulate(p: Params) -> Result:
    check(p, positive=("terms",), non_negative=("first", "second"))
    for name in ("first", "second", "terms"):
        if getattr(p, name) != int(getattr(p, name)):
            raise InvalidParameter(name, "Informe um número inteiro.")
    if p.terms < 3:
        raise InvalidParameter("terms", "São necessários pelo menos 3 termos.")
    values = [int(p.first), int(p.second)]
    while len(values) < int(p.terms):
        values.append(values[-1] + values[-2])
    return Result(p, values)
