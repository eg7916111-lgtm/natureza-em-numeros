from content.physics import _rows

KINETICS = {
    "Introdução": "A cinética química estuda a rapidez com que as substâncias se transformam e os fatores que a influenciam.",
    "O fenômeno": "Em muitas reações, a transformação é rápida enquanto há bastante reagente e fica mais lenta à medida "
        "que ele se esgota.",
    "Fundamentação teórica": "Em uma reação de primeira ordem, a velocidade é proporcional à concentração do reagente, "
        "e o fator de proporcionalidade é a constante de velocidade k. Disso resulta um decaimento exponencial, com "
        "meia-vida ln 2/k, que não depende da concentração inicial. A constante k varia com a temperatura, segundo a "
        "equação de Arrhenius.",
    "Limitações": "Uma única reação irreversível de primeira ordem, A → B, em volume e temperatura constantes. O 'E se...?' "
        "da temperatura supõe energia de ativação de 50 kJ/mol e temperatura de partida de 25 °C. Os valores são "
        "ilustrativos e não representam uma reação específica.",
}
KINETICS_VARIABLES = _rows(
    ("[A]", "concentração do reagente", "mol/L"), ("[A]₀", "concentração inicial", "mol/L"),
    ("[B]", "concentração do produto", "mol/L"), ("k", "constante de velocidade", "1/min"), ("t", "tempo", "min"))

ARRHENIUS = {
    "Introdução": "Alimentos estragam mais depressa fora da geladeira. A temperatura influencia a rapidez de muitas reações.",
    "O fenômeno": "Para reagir, as moléculas precisam de uma energia mínima, a energia de ativação. Com a temperatura mais "
        "alta, uma fração maior delas tem essa energia, e a reação fica mais rápida.",
    "Fundamentação teórica": "A equação de Arrhenius relaciona a constante de velocidade k à temperatura absoluta T, à "
        "energia de ativação Ea e ao fator pré-exponencial A. A temperatura precisa estar em kelvin: T(K) = t(°C) + 273,15. "
        "O gráfico de ln k em função de 1/T é uma reta de inclinação −Ea/R.",
    "Limitações": "Ea e A são tratados como constantes, o que é adequado a intervalos moderados de temperatura. O modelo não "
        "representa catalisadores, mudanças de mecanismo nem a desnaturação de enzimas. Os valores são ilustrativos.",
}
ARRHENIUS_VARIABLES = _rows(
    ("k", "constante de velocidade", "1/s"), ("A", "fator pré-exponencial", "1/s"), ("Ea", "energia de ativação", "kJ/mol"),
    ("R", "constante dos gases, 8,314462618", "J/(mol·K)"), ("T", "temperatura absoluta", "K"))

DILUTION = {
    "Introdução": "Preparar um suco concentrado com água é uma diluição: o volume aumenta, e a solução fica mais fraca.",
    "O fenômeno": "Ao acrescentar solvente, a quantidade de soluto não muda, mas fica distribuída em um volume maior. Ao "
        "misturar duas soluções do mesmo soluto, as quantidades se somam.",
    "Fundamentação teórica": "A quantidade de soluto é o produto da concentração pelo volume. Na diluição, ela se conserva: "
        "C₁V₁ = C₂V₂, em que V₂ é o volume final. Na mistura de soluções do mesmo soluto, a concentração final é a média "
        "ponderada pelos volumes.",
    "Limitações": "O mesmo soluto nas duas soluções, sem reação, com volumes aditivos e mistura completa. Não representa "
        "limite de solubilidade nem calor liberado na diluição. Não use o simulador para preparar soluções reais.",
}
DILUTION_VARIABLES = _rows(
    ("C₁", "concentração da solução do começo", "mol/L"), ("V₁", "volume da solução do começo", "mL"),
    ("Cₐ", "concentração do líquido acrescentado (0 para água)", "mol/L"), ("Vₐ", "volume acrescentado", "mL"),
    ("V₂ = V₁ + Vₐ", "volume final", "mL"), ("C₂", "concentração final", "mol/L"))
