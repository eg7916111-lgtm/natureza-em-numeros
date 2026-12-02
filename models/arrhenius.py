"""Equação de Arrhenius, com temperatura absoluta em kelvin."""
from dataclasses import dataclass
import math
import numpy as np
from models.checks import check

R = 8.314462618  # J/(mol·K)
POINTS, SPAN = 201, 40.0

@dataclass(frozen=True)
class Params:
    log_a: float        # log10 do fator pré-exponencial em 1/s
    energy: float       # kJ/mol
    temperature: float  # K

@dataclass(frozen=True)
class Result:
    params: Params
    t: np.ndarray

    def ln_k(self, temperature):
        p = self.params
        return p.log_a * math.log(10) - 1000 * p.energy / (R * np.asarray(temperature, dtype=float))

    @property
    def constant(self) -> float:
        return float(np.exp(self.ln_k(self.params.temperature)))

    def ratio(self, temperature):
        """Quantas vezes a constante de velocidade muda em relação à temperatura escolhida."""
        return np.exp(self.ln_k(temperature) - self.ln_k(self.params.temperature))

    @property
    def relative(self) -> np.ndarray:
        return self.ratio(self.t)

    @property
    def celsius(self) -> float:
        return self.params.temperature - 273.15

def simulate(p: Params) -> Result:
    check(p, positive=("energy", "temperature"))
    low = max(1.0, p.temperature - SPAN)
    return Result(p, np.linspace(low, p.temperature + SPAN, POINTS))
