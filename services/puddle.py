"""História da poça de mar: o sal fica e a água vai embora (Usiglio, 1849 apud Clarke, 1924, p. 220)."""

SALT, WATER = 30, 1000  # valores de exemplo: gramas de sal comum em 1 litro (1000 ml) de água
PATTERN = (3, 4, 6)
GUESSES = (30, 60, 120)
MOMENTS = ("Na metade", "Em um quarto", "Em um décimo")
# Medidas para 1 litro no início: ml de água que restam e gramas de sal comum depositadas nessa etapa.
MEASURED = ((1000, 0), (533, 0), (316, 0), (245, 0), (190, 0), (144.5, 0), (131, 0), (112, 0), (95, 3.2614),
            (64, 9.65), (39, 7.896), (30.2, 2.624), (23, 2.272), (16.2, 1.404))
LEFT = 2.5885  # sal comum ainda dissolvido na última etapa
TOTAL = 29.6959  # total de sal comum da tabela

def times(water: float) -> float:
    """Quantas vezes o sal está mais concentrado, sem perder sal."""
    return WATER / water

def per_liter(water: float, salt: float = SALT) -> float:
    return salt * times(water)

def deposited(water: float) -> float:
    """Sal comum já depositado na última medida feita até esse volume."""
    return round(sum(grams for left, grams in MEASURED if left >= water), 4)

def dissolved(water: float) -> float:
    return per_liter(water, TOTAL - deposited(water))

def rows() -> list[list[float]]:
    return [[water, deposited(water)] for water, _ in MEASURED]
