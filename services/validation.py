"""Validação matemática: cada linha compara um valor calculado pelo modelo com uma referência independente."""
from dataclasses import dataclass, replace
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from models import (arrhenius, chaos, dilution, fibonacci, fractals, heat, kinetics, motion, population, predator_prey,
                    sir, waves)

@dataclass(frozen=True)
class Check:
    area: str
    simulation: str
    quantity: str
    reference: str
    expected: float
    obtained: float
    tolerance: float  # relativa, ou absoluta quando o esperado é zero

    @property
    def error(self) -> float:
        gap = abs(self.obtained - self.expected)
        return gap if self.expected == 0 else gap / abs(self.expected)

    @property
    def passed(self) -> bool:
        return math.isfinite(self.obtained) and self.error <= self.tolerance

def _integrate(rhs, start, end, method="DOP853"):
    s = solve_ivp(rhs, (0, end), start, method=method, rtol=1e-11, atol=1e-11)
    if not s.success:
        raise RuntimeError(s.message)
    return s.y[:, -1]

def run() -> list[Check]:
    out = []

    def add(*args):
        out.append(Check(*args))

    p = population.Params(50, .2, 1000, 30)
    s = population.simulate(p)
    number = "Integração numérica independente"
    add("Biologia", "Crescimento populacional", "N(30) exponencial", number,
        _integrate(lambda t, n: .2 * n, [50], 30)[0], s.exp_n[-1], 1e-6)
    add("Biologia", "Crescimento populacional", "N(30) logístico", number,
        _integrate(lambda t, n: .2 * n * (1 - n / 1000), [50], 30)[0], s.log_n[-1], 1e-6)

    v = predator_prey.simulate(predator_prey.Params(1, .1, .075, 1.5, 10, 5, 30))
    h = .075 * v.x - 1.5 * np.log(v.x) + .1 * v.y - np.log(v.y)
    add("Biologia", "Predadores e presas", "Quantidade conservada no fim", "Valor no início", h[0], h[-1], 1e-6)
    small = predator_prey.simulate(predator_prey.Params(1, .1, .075, 1.5, 20.2, 10, 60))
    add("Biologia", "Predadores e presas", "Período em pequenas oscilações (anos)", "Teoria linear, 2π/√(αγ)",
        small.linear_period, small.period, 1e-2)

    e = sir.simulate(sir.Params(1000, 10, 0, .4, .1, 160))
    add("Biologia", "Propagação de doenças", "Pico de infectados", "Fórmula do pico",
        750 + 250 * math.log(250 / 990), e.peak_value, 1e-6)
    late = sir.simulate(sir.Params(1000, 10, 0, .4, .1, 2000))
    add("Biologia", "Propagação de doenças", "Suscetíveis ao fim da epidemia", "Equação do tamanho final",
        brentq(lambda z: z - 250 * math.log(z) - (1000 - 250 * math.log(990)), 1e-9, 250), late.s[-1], 1e-5)

    m = motion.simulate(motion.Params(0, 10, -2, 12))
    add("Física", "Movimento dos corpos", "Posição final (m)", number,
        _integrate(lambda t, w: [w[1], -2], [0, 10], 12)[0], m.s[-1], 1e-8)
    add("Física", "Movimento dos corpos", "Distância percorrida (m)", "Cálculo manual: 25 + 49", 74, m.distance, 1e-12)

    w = waves.Params(1.3, .7, .5, 2, 144)
    dense = waves.Result(w, np.linspace(0, 2, 40001))
    add("Física", "Ondas e interferência", "Amplitude da soma (m)", "Máximo da curva calculada ponto a ponto",
        dense.at(.3)[2].max(), waves.simulate(w).amplitude, 1e-6)
    same = waves.simulate(replace(w, a2=1.3, phase=180))
    add("Física", "Ondas e interferência", "Amplitude com cancelamento total (m)", "Teoria", 0, same.amplitude, 1e-9)

    c = heat.simulate(heat.Params(90, 25, .05, 60))
    add("Física", "Transferência de calor", "Temperatura final (°C)", number,
        _integrate(lambda t, y: -.05 * (y - 25), [90], 60)[0], c.final, 1e-8)
    add("Física", "Transferência de calor", "Temperatura após ln 2/k (°C)", "Metade da diferença: 57,5",
        57.5, heat.simulate(heat.Params(90, 25, .05, c.half)).final, 1e-10)

    k = kinetics.simulate(kinetics.Params(1, .05, 60))
    add("Química", "Velocidade das reações", "[A] final (mol/L)", number,
        _integrate(lambda t, y: -.05 * y, [1], 60)[0], k.a[-1], 1e-8)
    a = arrhenius.simulate(arrhenius.Params(11, 60, 298.15))
    add("Química", "Temperatura e reações", "Inclinação de ln k por 1/T (K)", "Teoria, −Ea/R",
        -60000 / arrhenius.R, np.polyfit(1 / a.t, a.ln_k(a.t), 1)[0], 1e-8)
    d = dilution.simulate(dilution.Params(2, 100, 0, 300))
    add("Química", "Concentração e diluição", "Concentração final (mol/L)", "Cálculo manual: 2 × 100/400", .5, d.final, 1e-12)
    mix = dilution.simulate(dilution.Params(2, 100, .5, 200))
    add("Química", "Concentração e diluição", "Soluto após a mistura (mmol)", "Soma das quantidades: 200 + 100",
        300, mix.final * mix.volume, 1e-12)

    f = fibonacci.simulate(fibonacci.Params(0, 1, 40))
    add("Matemática", "Sequência de Fibonacci", "F(39)", "Fórmula de Binet",
        round(fibonacci.PHI ** 39 / math.sqrt(5)), f.values[39], 0)
    add("Matemática", "Sequência de Fibonacci", "Razão F(39)/F(38)", "Número de ouro", fibonacci.PHI, f.last_ratio, 1e-12)
    t = fractals.simulate(fractals.Params(2, 1, 0, 0, 1, 6))
    add("Matemática", "Geometria fractal", "Triângulos após 6 recortes", "Teoria, 3⁶", 729, len(t.triangles), 0)
    j = fractals.simulate(fractals.Params(1, 300, 0, 0, 1, 0))
    cell = (j.x[1] - j.x[0]) * (j.y[1] - j.y[0])
    add("Matemática", "Geometria fractal", "Área do conjunto de Julia com c = 0", "Área do disco unitário, π",
        math.pi, float((j.counts >= 300).sum() * cell), 2e-2)
    theta = math.asin(math.sqrt(.2))
    add("Matemática", "Teoria do caos", "x(10) com r = 4", "Solução exata, sen²(2ⁿθ)",
        math.sin(2 ** 10 * theta) ** 2, chaos.simulate(chaos.Params(4, .2, 10)).x[10], 1e-8)
    add("Matemática", "Teoria do caos", "Ponto fixo com r = 2,8", "Teoria, 1 − 1/r",
        1 - 1 / 2.8, chaos.simulate(chaos.Params(2.8, .2, 60)).attractor[0], 1e-6)
    return out
