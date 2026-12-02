SECTIONS = {
    "Introdução": "Em um ecossistema, predadores dependem das presas para se alimentar, e as presas são afetadas "
        "pela quantidade de predadores. Essa relação pode produzir oscilações nas duas populações.",
    "O fenômeno": "Quando há poucas raposas, os coelhos se multiplicam. A abundância de coelhos favorece as raposas, "
        "que passam a caçar mais. Os coelhos diminuem, falta alimento às raposas, e elas também diminuem. "
        "Com menos raposas, os coelhos voltam a crescer.",
    "Fundamentação teórica": "O modelo de Lotka-Volterra supõe que, sem predadores, as presas crescem "
        "exponencialmente e que, sem presas, os predadores diminuem exponencialmente. Os encontros são proporcionais "
        "ao produto xy. O equilíbrio não trivial é x* = γ/δ e y* = α/β, e as demais trajetórias com populações "
        "positivas são fechadas no diagrama de fase, ao longo das quais δx − γ ln x + βy − α ln y é constante.",
    "Limitações": "As presas não têm limite de recursos, o predador depende de uma única presa e o consumo é "
        "proporcional aos encontros, sem saciação. O modelo não considera acaso, idade, espaço nem migração e trata "
        "as populações como contínuas. Os valores são ilustrativos e não representam espécies reais.",
}
VARIABLES = [
    {"Símbolo": "x", "Significado": "presas (coelhos)", "Unidade": "indivíduos"},
    {"Símbolo": "y", "Significado": "predadores (raposas)", "Unidade": "indivíduos"},
    {"Símbolo": "α", "Significado": "taxa de crescimento das presas", "Unidade": "1/ano"},
    {"Símbolo": "β", "Significado": "taxa de predação", "Unidade": "1/(predador·ano)"},
    {"Símbolo": "δ", "Significado": "conversão da caça em predadores", "Unidade": "1/(presa·ano)"},
    {"Símbolo": "γ", "Significado": "mortalidade dos predadores", "Unidade": "1/ano"},
    {"Símbolo": "t", "Significado": "tempo", "Unidade": "anos"},
]
