NOTICE = ("Este é um modelo matemático simplificado, para estudo. Ele não prevê epidemias reais e não orienta decisões "
          "médicas ou de saúde pública. Os valores são ilustrativos e não representam uma doença específica.")
SECTIONS = {
    "Introdução": "Modelos epidemiológicos dividem a população em grupos e descrevem como as pessoas passam de um "
        "grupo a outro. O modelo SIR usa três: suscetíveis, infectados e recuperados.",
    "O fenômeno": "Uma pessoa infectada pode transmitir a doença a quem ainda é suscetível. Com o tempo, parte da "
        "população se recupera e deixa de ser suscetível, os contatos que geram novas infecções se tornam menos "
        "frequentes e o número de infectados passa a diminuir.",
    "Fundamentação teórica": "A taxa de transmissão β e a taxa de recuperação γ determinam o número básico de "
        "reprodução, ℛ₀ = β/γ: quantas pessoas, em média, um infectado contaminaria em uma população inteiramente "
        "suscetível. O crescimento inicial depende de ℛₑ(0) = ℛ₀S(0)/N. Se for maior que 1, o número de infectados "
        "aumenta no início. O tempo médio de infecção é 1/γ.",
    "Limitações": "A população é fechada e homogênea: todos têm a mesma chance de contato. Não há nascimentos, mortes, "
        "período de incubação, perda de imunidade, medidas de controle nem acaso, e os parâmetros são constantes. "
        "O modelo trata o número de pessoas como contínuo.",
}
VARIABLES = [
    {"Símbolo": "N", "Significado": "população total", "Unidade": "pessoas"},
    {"Símbolo": "S", "Significado": "suscetíveis, que podem pegar a doença", "Unidade": "pessoas"},
    {"Símbolo": "I", "Significado": "infectados, que estão doentes", "Unidade": "pessoas"},
    {"Símbolo": "R", "Significado": "recuperados", "Unidade": "pessoas"},
    {"Símbolo": "R(0)", "Significado": "recuperados no início", "Unidade": "pessoas"},
    {"Símbolo": "ℛ₀", "Significado": "número básico de reprodução, β/γ", "Unidade": "sem unidade"},
    {"Símbolo": "β", "Significado": "taxa de transmissão", "Unidade": "1/dia"},
    {"Símbolo": "γ", "Significado": "taxa de recuperação", "Unidade": "1/dia"},
    {"Símbolo": "t", "Significado": "tempo", "Unidade": "dias"},
]
