SECTIONS = {
    "Introdução": "Uma população é um conjunto de indivíduos da mesma espécie que vive em determinada "
        "área. Seu tamanho varia com nascimentos, mortes e migrações. Modelos matemáticos isolam parte "
        "desses fatores para investigar como cada um influencia a trajetória da população.",
    "O fenômeno": "Quando há recursos em abundância, cada indivíduo contribui, em média, com a mesma "
        "taxa de crescimento, e o aumento total é proporcional ao tamanho da população. À medida que "
        "alimento, espaço ou abrigo se tornam escassos, a competição reduz essa taxa.",
    "Fundamentação teórica": "O modelo exponencial supõe taxa per capita constante. O modelo logístico "
        "supõe que ela diminui linearmente com N e se anula quando N = K, a capacidade de suporte. "
        "Para populações pequenas em relação a K, os dois modelos são quase iguais. O crescimento "
        "logístico é máximo em N = K/2, e K é um equilíbrio estável quando r > 0.",
    "Limitações": "Os modelos supõem parâmetros constantes, população homogênea e N contínuo. Não "
        "consideram migração, estrutura etária, acaso, atrasos na resposta ao ambiente nem variação de "
        "K. Os valores padrão são ilustrativos e não representam uma espécie real. Os resultados não "
        "constituem previsão para populações reais.",
}
VARIABLES = [
    {"Símbolo": "N(t)", "Significado": "população no instante t", "Unidade": "indivíduos"},
    {"Símbolo": "N₀", "Significado": "população inicial", "Unidade": "indivíduos"},
    {"Símbolo": "r", "Significado": "taxa intrínseca de crescimento", "Unidade": "1/dia"},
    {"Símbolo": "K", "Significado": "capacidade de suporte", "Unidade": "indivíduos"},
    {"Símbolo": "t", "Significado": "tempo", "Unidade": "dias"},
]
