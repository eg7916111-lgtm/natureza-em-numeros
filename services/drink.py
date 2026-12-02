"""História da bebida quente: a diferença para a sala cai pela metade (exemplo) e água medida (Gieseking)."""
import math
from models.heat import Params, simulate

ROOM, START, HALF, TOTAL = 24, 88, 10, 40  # valores de exemplo; minutos e °C
GUESSES = (0, 28, 44)
MEASURED_ROOM = 23
SMALL, BIG = "A de 100 ml", "A de 800 ml"
# Temperaturas medidas por Gieseking, de 5 em 5 minutos: minuto, 100 ml e 800 ml (°C).
MEASURED = ((0, 100, 100), (5, 70, 88), (10, 57, 76), (15, 50, 70), (20, 45, 63), (25, 41, 59), (30, 38, 54),
            (35, 36, 50), (40, 34, 47), (45, 33, 45), (50, 31, 43), (55, 30, 41), (60, 29, 40))
RATE = 0.0327  # ritmo calculado por Gieseking para 800 ml

def temperature(minute: float) -> float:
    return simulate(Params(START, ROOM, math.log(2) / HALF, minute)).final if minute else float(START)

def gaps(steps: int = TOTAL // HALF) -> list[int]:
    return [round(temperature(n * HALF)) - ROOM for n in range(steps + 1)]

def curve(minutes: int = TOTAL) -> list[list[float]]:
    return [[m, round(temperature(m), 2)] for m in range(minutes + 1)]

def measured() -> list[list[list[int]]]:
    return [[[row[0], row[i]] for row in MEASURED] for i in (1, 2)]

def real(minute: int) -> tuple[int, int]:
    return next(row[1:] for row in MEASURED if row[0] == minute)

def predicted(minute: int) -> int:
    """O que a regra, com o ritmo da fonte, prevê para a água de 800 ml."""
    return round(simulate(Params(100, MEASURED_ROOM, RATE, minute)).final)
