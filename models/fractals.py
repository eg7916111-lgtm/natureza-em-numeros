"""Conjuntos de Mandelbrot e Julia, e triângulo de Sierpinski."""
from dataclasses import dataclass
import math
import numpy as np
from models.checks import check
from models.errors import InvalidParameter

MANDELBROT, JULIA, SIERPINSKI = 0, 1, 2
WIDTH, HEIGHT = 301, 241

@dataclass(frozen=True)
class Params:
    kind: float
    iterations: float
    cr: float
    ci: float
    zoom: float
    depth: float

@dataclass(frozen=True)
class Result:
    params: Params
    x: np.ndarray | None
    y: np.ndarray | None
    counts: np.ndarray | None      # passos até escapar (iterations = não escapou)
    triangles: np.ndarray | None   # (n, 3, 2)

    @property
    def kept(self) -> float:
        """Percentual de pontos que não escaparam, ou da área que resta no triângulo."""
        if self.triangles is not None:
            return 100 * 0.75 ** int(self.params.depth)
        return float(100 * np.mean(self.counts >= self.params.iterations))

    @property
    def connected(self) -> bool:
        """Se a órbita de zero não escapou nas iterações feitas (critério para o conjunto de Julia)."""
        c = complex(self.params.cr, self.params.ci)
        return bool(escape(np.array([0j]), np.array([c]), int(self.params.iterations))[0] >= self.params.iterations)

def escape(z, c, iterations: int) -> np.ndarray:
    z = np.array(z, dtype=complex)
    c = np.broadcast_to(c, z.shape)
    counts = np.full(z.shape, iterations, dtype=int)
    active = np.ones(z.shape, dtype=bool)
    # |z| > max(2, |c|) garante que a órbita cresce sem limite.
    limit = np.maximum(2.0, np.abs(c))
    for step in range(iterations):
        out = active & (np.abs(z) > limit)
        counts[out] = step
        active &= ~out
        if not active.any():
            break
        z[active] = z[active] ** 2 + c[active]
    return counts

def sierpinski(depth: int) -> np.ndarray:
    base = np.array([[[0, 0], [1, 0], [0.5, math.sqrt(3) / 2]]])
    for _ in range(depth):
        a, b, c = base[:, 0], base[:, 1], base[:, 2]
        ab, bc, ca = (a + b) / 2, (b + c) / 2, (c + a) / 2
        base = np.concatenate([np.stack(t, axis=1) for t in ((a, ab, ca), (ab, b, bc), (ca, bc, c))])
    return base

def simulate(p: Params) -> Result:
    check(p, positive=("iterations", "zoom"), non_negative=("kind", "depth"))
    for name, high in (("kind", 2), ("iterations", 500), ("depth", 8)):
        value = getattr(p, name)
        if value != int(value) or value > high:
            raise InvalidParameter(name, f"Informe um número inteiro de até {high}.")
    if p.kind == SIERPINSKI:
        return Result(p, None, None, None, sierpinski(int(p.depth)))
    center = -0.75 if p.kind == MANDELBROT else 0.0
    if p.kind == MANDELBROT and p.zoom > 1:
        center = -0.743643887037151  # ponto da fronteira, para a ampliação mostrar detalhes
    cy = 0.131825904205330 if p.kind == MANDELBROT and p.zoom > 1 else 0.0
    half = 1.75 / p.zoom
    x = center + np.linspace(-half, half, WIDTH)
    y = cy + np.linspace(-half, half, WIDTH)[(WIDTH - HEIGHT) // 2:(WIDTH + HEIGHT) // 2]
    plane = x[None, :] + 1j * y[:, None]
    if p.kind == MANDELBROT:
        counts = escape(np.zeros_like(plane), plane, int(p.iterations))
    else:
        counts = escape(plane, np.array(complex(p.cr, p.ci)), int(p.iterations))
    return Result(p, x, y, counts, None)
