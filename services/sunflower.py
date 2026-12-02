"""História de Fibonacci: girassol desenhado pelo modelo de Vogel, com dados reais de contagem."""
from models.fibonacci import GOLDEN_ANGLE, Params, seeds, simulate

SEEDS = 500
SEQUENCE = simulate(Params(1, 1, 10)).values
SPIRALS = {"Para um lado": SEQUENCE[-2], "Para o outro lado": SEQUENCE[-1]}
ANGLES = {"Um terço de volta (120°)": 120.0, "Quase igual ao da flor (135°)": 135.0,
          "O giro do girassol (cerca de 137,5°)": GOLDEN_ANGLE}
# Swinton e Ochu (2016), Tabela 1, contagens conferidas em fotografias.
COUNTED, FIBONACCI = 768, 565

def scene(angle: float = GOLDEN_ANGLE, spirals: int | None = None, bar: bool = False) -> dict:
    x, y = seeds(angle, SEEDS)
    data = {"x": x.round(4).tolist(), "y": y.round(4).tolist(), "bar": bar}
    if spirals:
        a, b = SPIRALS.values()
        data |= {"m": spirals, "step": (b if spirals == a else a) % spirals}
    return data

def next_options() -> tuple[int, ...]:
    """Continuação de 1, 1, 2, 3, 5, 8, entre duas respostas erradas."""
    return 11, SEQUENCE[6], 16
