from content.physics import _rows

FIBONACCI = {
    "Introdução": "Na sequência de Fibonacci, que começa com 0 e 1, cada número é a soma dos dois anteriores.",
    "O fenômeno": "Números dessa sequência aparecem na contagem de espirais de algumas plantas, como certas inflorescências "
        "de girassol. A disposição das sementes pode ser imitada girando um ângulo constante entre uma semente e a seguinte.",
    "Fundamentação teórica": "A recorrência é F(n) = F(n−1) + F(n−2). A razão entre termos seguidos tende ao número de ouro, "
        "φ = (1 + √5)/2, qualquer que seja o começo não nulo com termos não negativos. O ângulo áureo, 360°(1 − 1/φ), "
        "é de cerca de 137,5°.",
    "Limitações": "A proporção áurea não aparece obrigatoriamente em todos os organismos ou estruturas naturais, e muitas "
        "alegações populares não se confirmam em medições. O desenho das sementes é um modelo geométrico, que não descreve "
        "o crescimento biológico da planta.",
}
FIBONACCI_VARIABLES = _rows(
    ("F(n)", "termo de posição n", "sem unidade"), ("n", "posição do termo, a partir de 0", "sem unidade"),
    ("φ", "número de ouro", "sem unidade"))

FRACTALS = {
    "Introdução": "Fractais são figuras com detalhes em muitas escalas. Alguns nascem de uma regra muito simples repetida "
        "muitas vezes.",
    "O fenômeno": "Samambaias, litorais e vasos sanguíneos lembram fractais em uma faixa limitada de escalas. Os fractais "
        "matemáticos têm detalhes em todas as escalas.",
    "Fundamentação teórica": "Autossimilaridade é a semelhança entre a parte e o todo. Iteração é a repetição de uma regra. "
        "Nos conjuntos de Mandelbrot e Julia, a regra é z(n+1) = z(n)² + c, nos números complexos, e se observa se a "
        "sequência foge para o infinito. No triângulo de Sierpinski, retira-se o triângulo central de cada triângulo. Sua "
        "dimensão fractal é ln 3/ln 2, entre 1 e 2.",
    "Limitações": "O número de iterações é finito, e pontos que escapariam mais tarde são contados como se não escapassem. A "
        "imagem tem resolução limitada. Objetos naturais não são fractais exatos.",
}
FRACTALS_VARIABLES = _rows(
    ("z", "número complexo que é transformado", "sem unidade"), ("c", "número complexo da regra", "sem unidade"),
    ("n", "número de iterações", "sem unidade"), ("D", "dimensão fractal", "sem unidade"))

CHAOS = {
    "Introdução": "Uma regra simples, sem nada de aleatório, pode gerar resultados muito difíceis de prever.",
    "O fenômeno": "O mapa logístico imita uma população que muda de uma geração para outra. Conforme o ritmo de reprodução, "
        "ela desaparece, se estabiliza, oscila ou varia de modo caótico.",
    "Fundamentação teórica": "No mapa x(n+1) = r·x(n)·(1 − x(n)), o ponto fixo 1 − 1/r é estável para r entre 1 e 3. Acima "
        "de 3, ocorrem duplicações de período, até o caos, a partir de r próximo de 3,57, com janelas periódicas. Um sistema "
        "determinístico é aquele em que o estado atual define o próximo. Isso não garante previsão a longo prazo, pois, no "
        "caos, erros minúsculos no começo crescem. O expoente de Lyapunov mede esse crescimento.",
    "Limitações": "O mapa é um modelo idealizado, com tempo em passos e um único parâmetro. Períodos maiores que 64 e "
        "convergências muito lentas, como em r = 3, não são classificados. A aritmética do computador tem precisão finita, "
        "e, no caos, os valores calculados se afastam dos exatos após algumas dezenas de passos.",
}
CHAOS_VARIABLES = _rows(
    ("x(n)", "população no passo n, como fração do máximo", "sem unidade"), ("x₀", "valor inicial", "sem unidade"),
    ("r", "ritmo de reprodução", "sem unidade"), ("n", "número do passo", "passos"))
