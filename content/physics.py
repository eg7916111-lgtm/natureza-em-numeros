def _rows(*rows):
    return [dict(zip(("Símbolo", "Significado", "Unidade"), row)) for row in rows]

MOTION = {
    "Introdução": "A cinemática descreve como a posição e a velocidade de um corpo mudam com o tempo, sem tratar das "
        "forças que causam o movimento.",
    "O fenômeno": "Um corpo em linha reta pode manter a velocidade, ganhar velocidade ou perdê-la. Se a velocidade e a "
        "aceleração têm sentidos opostos, ele freia. Se a aceleração continua depois que ele para, o sentido se inverte.",
    "Fundamentação teórica": "Com aceleração constante, a velocidade varia linearmente com o tempo e a posição é uma "
        "função do segundo grau. Se a aceleração é nula, a posição varia linearmente. O deslocamento é a diferença "
        "entre as posições final e inicial. A distância percorrida soma os trechos nos dois sentidos.",
    "Limitações": "A aceleração é constante, o corpo é tratado como um ponto e o movimento ocorre em uma dimensão. "
        "Atrito e resistência do ar não são representados explicitamente. Um freio real deixa de atuar quando o corpo "
        "para, e a fórmula, não. Os valores são ilustrativos.",
}
MOTION_VARIABLES = _rows(
    ("s", "posição", "m"), ("s₀", "posição inicial", "m"), ("v₀", "velocidade inicial", "m/s"),
    ("v", "velocidade", "m/s"), ("a", "aceleração", "m/s²"), ("t", "tempo", "s"))

WAVES = {
    "Introdução": "Uma onda transporta energia sem transportar matéria de um lugar a outro. Quando duas ondas se "
        "encontram, seus efeitos se somam ponto a ponto.",
    "O fenômeno": "Se as cristas coincidem, a soma fica mais alta: é a interferência construtiva. Se a crista de uma "
        "coincide com o vale da outra, a soma fica mais baixa: é a interferência destrutiva.",
    "Fundamentação teórica": "Uma onda harmônica é descrita por sua amplitude A, frequência f, comprimento de onda λ e "
        "fase φ. O período é 1/f, e a velocidade, λf. Na superposição de duas ondas de mesma frequência, comprimento e "
        "sentido, a soma também é harmônica, e sua amplitude depende da diferença de fase.",
    "Limitações": "As ondas são harmônicas e têm o mesmo sentido, a mesma frequência e o mesmo comprimento. Não há perda "
        "de energia, reflexão nem dispersão. Os valores são ilustrativos.",
}
WAVES_VARIABLES = _rows(
    ("y", "deslocamento do meio", "m"), ("A", "amplitude, a altura da onda", "m"), ("x", "posição", "m"),
    ("t", "tempo", "s"), ("f", "frequência", "Hz"), ("λ", "comprimento de onda", "m"),
    ("k = 2π/λ", "número de onda", "rad/m"), ("ω = 2πf", "frequência angular", "rad/s"),
    ("Δφ", "diferença de fase", "graus, convertidos em radianos no cálculo"))

HEAT = {
    "Introdução": "Quando um objeto e o ambiente têm temperaturas diferentes, há transferência de calor do mais quente "
        "para o mais frio, até que as temperaturas se aproximem.",
    "O fenômeno": "Um café quente esfria depressa no começo, quando a diferença para o ambiente é grande, e devagar "
        "depois. Um suco gelado faz o contrário: esquenta depressa no começo e devagar depois.",
    "Fundamentação teórica": "A lei de resfriamento de Newton supõe que a taxa de variação da temperatura é proporcional "
        "à diferença entre o objeto e o ambiente. Disso resulta uma aproximação exponencial. O tempo para a diferença "
        "cair à metade, ln 2/k, não depende da temperatura inicial.",
    "Limitações": "O modelo supõe temperatura uniforme no objeto, ambiente constante, k constante e ausência de mudança "
        "de estado. É adequado sobretudo a diferenças moderadas de temperatura, e o limite depende das condições do "
        "experimento. Os valores de k são ilustrativos e não foram medidos.",
}
HEAT_VARIABLES = _rows(
    ("T", "temperatura do objeto", "°C"), ("T₀", "temperatura inicial", "°C"), ("Tₐ", "temperatura do ambiente", "°C"),
    ("k", "constante de resfriamento", "1/min"), ("t", "tempo", "min"))
