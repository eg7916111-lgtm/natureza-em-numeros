SUP = str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹")

def fmt(value: float, digits: int = 2) -> str:
    if value != 0 and (abs(value) >= 1e9 or abs(value) < 10 ** -digits):
        mantissa, exponent = f"{value:.{digits}e}".split("e")
        return f"{mantissa.replace('.', ',')} × 10{str(int(exponent)).translate(SUP)}"
    return f"{value:,.{digits}f}".translate(str.maketrans(",.", ".,"))

def decimal(value: float, digits: int = 1) -> str:
    """Número por extenso, sem notação científica, para textos simples."""
    return f"{round(float(value), digits) + 0.0:,.{digits}f}".translate(str.maketrans(",.", ".,"))
