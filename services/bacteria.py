"""História das bactérias: dobra a cada divisão (Parker et al., 2016) e freia com comida limitada."""
import math
from models.population import Params, simulate

DIVISIONS = 10
MINUTES = 20  # E. coli em condições ideais de laboratório (Parker et al., 2016)
CAPACITY = 100  # valor de exemplo para a situação com pouca comida
FOOD = ("Comida de sobra", "Pouca comida")
GUESSES = (20, 100, 2 ** DIVISIONS)

def counts(food: str = FOOD[0], divisions: int = DIVISIONS) -> list[int]:
    result = simulate(Params(1, math.log(2), CAPACITY, DIVISIONS))
    values = result.exp_n if food == FOOD[0] else result.log_n
    step = (len(result.t) - 1) // DIVISIONS
    return [round(float(v)) for v in values[::step]][:divisions + 1]

def elapsed() -> str:
    hours, minutes = divmod(DIVISIONS * MINUTES, 60)
    return f"{hours} horas e {minutes} minutos"
