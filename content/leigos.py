"""Explicações para quem nunca estudou o assunto: uma por experimento, guardada pelo prefixo da simulação.

Cada uma tem:
- resumo: o texto do cartão na aba Experimentos;
- blocos: "O que é", "No dia a dia", "Como experimentar" e "O que observar", mostrados no começo da página;
- palavras: termos que aparecem na página, explicados em linguagem simples.
"""

LEIGOS = {
    "pop": {
        "resumo": "Quando há comida de sobra, os animais se multiplicam cada vez mais depressa. Quando a comida é pouca, "
                  "o crescimento freia. Veja a diferença entre os dois casos em um gráfico.",
        "blocos": {
            "O que é": "Uma população é um grupo de seres vivos da mesma espécie que vive no mesmo lugar, como os coelhos "
                       "de um campo. Ela cresce quando nascem mais animais do que morrem.",
            "No dia a dia": "É o que acontece com bactérias em um alimento fora da geladeira ou com mosquitos depois da "
                            "chuva: no começo são poucos, e de repente parecem estar em toda parte.",
            "Como experimentar": "Escolha uma das situações prontas ou mude os controles: quantos animais há no começo, "
                                 "com que rapidez eles se multiplicam, quantos o lugar consegue alimentar e por quantos dias "
                                 "acompanhar. Depois selecione **Executar**.",
            "O que observar": "O gráfico tem duas linhas. A tracejada mostra o que aconteceria se a comida nunca acabasse: "
                              "ela sobe cada vez mais rápido. A cheia mostra o caso real, com comida limitada: ela sobe, "
                              "desacelera e para perto do máximo que o lugar sustenta.",
        },
        "palavras": {
            "População": "o grupo de animais da mesma espécie que está sendo contado.",
            "Capacidade do ambiente (K)": "o maior número de animais que o lugar consegue alimentar ao mesmo tempo.",
            "Taxa de crescimento (r)": "diz com que rapidez a população aumenta a cada dia.",
        },
    },
    "lv": {
        "resumo": "Coelhos servem de comida para raposas. Quando há muitos coelhos, as raposas aumentam; quando há "
                  "muitas raposas, os coelhos diminuem. O resultado é um ciclo que se repete.",
        "blocos": {
            "O que é": "Um predador é um animal que caça outro para comer, como a raposa. A presa é o animal caçado, como o "
                       "coelho. Um depende do outro: sem coelhos, as raposas passam fome.",
            "No dia a dia": "Na natureza isso acontece com lobos e alces, joaninhas e pulgões, peixes grandes e peixes "
                            "pequenos. Os números das duas espécies sobem e descem em ondas.",
            "Como experimentar": "Escolha uma situação pronta ou ajuste quantos coelhos e raposas há no começo, com que "
                                 "rapidez cada espécie se multiplica ou morre e quanto as raposas conseguem caçar. Depois "
                                 "selecione **Executar**.",
            "O que observar": "No primeiro gráfico, veja que o pico das raposas vem sempre depois do pico dos coelhos: "
                              "primeiro a comida aumenta, depois quem come. No diagrama de fase, as duas quantidades "
                              "aparecem juntas e o desenho forma uma volta fechada, sinal de que o ciclo se repete.",
        },
        "palavras": {
            "Predador": "o animal que caça, como a raposa.",
            "Presa": "o animal caçado, como o coelho.",
            "Diagrama de fase": "um gráfico com o número de coelhos em um eixo e o de raposas no outro, para ver os dois "
                                "ao mesmo tempo.",
        },
    },
    "sir": {
        "resumo": "Uma doença contagiosa passa de pessoa para pessoa. Veja quantas pessoas ficam doentes ao mesmo tempo "
                  "e por que algumas doenças se espalham muito mais que outras.",
        "blocos": {
            "O que é": "O modelo divide as pessoas em três grupos: as que ainda podem pegar a doença, as que estão doentes "
                       "e as que já se recuperaram e não pegam de novo. Com o tempo, as pessoas passam de um grupo para "
                       "o outro.",
            "No dia a dia": "É assim que uma gripe passa por uma escola: alguns colegas adoecem, contagiam outros, e depois "
                            "de um tempo a doença vai sumindo. Nem sempre todos chegam a pegar.",
            "Como experimentar": "Escolha uma situação pronta ou ajuste quantas pessoas há, quantas já estão doentes, com "
                                 "que facilidade a doença passa e com que rapidez as pessoas se recuperam. Depois "
                                 "selecione **Executar**.",
            "O que observar": "Siga a linha das pessoas doentes: ela sobe, chega a um pico e desce. Quanto mais fácil o "
                              "contágio, mais alto e mais cedo é esse pico. Se a recuperação for mais rápida que o "
                              "contágio, a doença quase não se espalha.",
        },
        "palavras": {
            "Suscetível": "a pessoa que ainda pode pegar a doença.",
            "Infectado": "a pessoa que está doente e pode passar a doença.",
            "Recuperado": "a pessoa que já teve a doença e, neste modelo, não pega de novo.",
            "Pico": "o momento em que há mais pessoas doentes ao mesmo tempo.",
        },
    },
    "mov": {
        "resumo": "Um carrinho anda em linha reta. Sabendo onde ele começa, a velocidade e quanto ela muda, dá para "
                  "prever onde ele estará a cada segundo.",
        "blocos": {
            "O que é": "Velocidade é quantos metros algo percorre em cada segundo. Aceleração é quanto essa velocidade "
                       "aumenta ou diminui a cada segundo. Com esses dois números, a matemática diz onde o carrinho vai estar.",
            "No dia a dia": "Um carro que sai do sinal verde acelera; um ônibus chegando ao ponto freia; um elevador sobe "
                            "com velocidade quase constante. Todos seguem as mesmas regras.",
            "Como experimentar": "Escolha uma situação pronta, como acelerando ou freando até parar, ou ajuste onde o "
                                 "carrinho começa, a velocidade inicial, quanto ela muda por segundo e por quanto tempo "
                                 "acompanhar. Depois selecione **Executar**.",
            "O que observar": "Há três gráficos: posição, velocidade e aceleração ao longo do tempo. Com velocidade "
                              "constante, a posição forma uma reta. Com aceleração, ela forma uma curva. Uma velocidade "
                              "negativa quer dizer que o carrinho está andando para trás.",
        },
        "palavras": {
            "Posição": "a distância do carrinho até um ponto de partida, em metros.",
            "Velocidade": "quantos metros o carrinho anda a cada segundo (m/s).",
            "Aceleração": "quanto a velocidade aumenta ou diminui a cada segundo (m/s²).",
        },
    },
    "wav": {
        "resumo": "Quando duas ondas se encontram, elas se somam. Às vezes ficam maiores, às vezes se apagam. Veja isso "
                  "acontecer em uma animação.",
        "blocos": {
            "O que é": "Uma onda é um movimento que sobe e desce e se espalha, como a ondulação na água. Quando duas ondas "
                       "passam pelo mesmo lugar, a altura de uma se soma à da outra. Isso se chama interferência.",
            "No dia a dia": "Fones com cancelamento de ruído usam esse efeito: produzem um som que apaga o barulho de "
                            "fora. Também se vê nas ondinhas de duas pedras jogadas juntas em um lago.",
            "Como experimentar": "Escolha uma situação pronta, como elas se reforçam ou elas se cancelam, ou ajuste a "
                                 "altura de cada onda, quantas vezes ela oscila por segundo, a distância entre duas cristas "
                                 "e o atraso de uma em relação à outra. Depois selecione **Calcular**.",
            "O que observar": "O gráfico mostra as duas ondas e a soma delas. Use **Executar** acima do gráfico para ver "
                              "o movimento. Quando as cristas coincidem, a soma fica mais alta. Quando a crista de uma "
                              "encontra o vale da outra, elas se cancelam.",
        },
        "palavras": {
            "Crista e vale": "o ponto mais alto e o ponto mais baixo de uma onda.",
            "Frequência": "quantas vezes a onda sobe e desce em um segundo, medida em hertz (Hz).",
            "Comprimento de onda": "a distância entre duas cristas seguidas.",
            "Fase": "o quanto uma onda está adiantada ou atrasada em relação à outra.",
        },
    },
    "heat": {
        "resumo": "Um café quente esfria depressa no começo e devagar depois, até ficar na temperatura da sala. Descubra "
                  "por que e o que muda esse tempo.",
        "blocos": {
            "O que é": "O calor sempre passa do que está mais quente para o que está mais frio. Quanto maior a diferença "
                       "de temperatura, mais rápido ele passa. Por isso a bebida esfria rápido no começo e devagar no fim.",
            "No dia a dia": "Um café na mesa, um suco gelado que esquenta ao sol, a comida que esfria no prato. A "
                            "garrafa térmica funciona porque deixa o calor passar muito devagar.",
            "Como experimentar": "Escolha uma situação pronta, como café na mesa ou suco gelado, ou ajuste a temperatura "
                                 "inicial, a do ambiente, a rapidez com que ele troca calor e por quantos minutos "
                                 "acompanhar. Depois selecione **Executar**.",
            "O que observar": "A curva de temperatura se aproxima da temperatura do ambiente, mas cada vez mais devagar. "
                              "No gráfico da taxa de variação, veja que a mudança é grande no começo e quase zero no fim.",
        },
        "palavras": {
            "Temperatura ambiente": "a temperatura do ar em volta, como a da sala.",
            "Constante k": "um número que diz com que rapidez o objeto troca calor. Quanto maior, mais rápido esfria ou esquenta.",
            "Taxa de variação": "quantos graus a temperatura muda a cada minuto.",
        },
    },
    "kin": {
        "resumo": "Em uma reação química, uma substância se transforma em outra. Veja quanto sobra a cada minuto e por que "
                  "a reação vai ficando mais lenta.",
        "blocos": {
            "O que é": "Uma reação química transforma substâncias em outras, como a ferrugem que se forma no ferro. Neste "
                       "experimento, uma substância A vira uma substância B, e a reação é mais rápida quando há mais A.",
            "No dia a dia": "Um comprimido efervescente na água, uma fruta cortada que escurece, um remédio que perde o "
                            "efeito com o tempo. Todas são reações com uma certa velocidade.",
            "Como experimentar": "Escolha uma situação pronta ou ajuste quanto há da substância no começo, com que "
                                 "rapidez ela reage e por quantos minutos acompanhar. Depois selecione **Executar**.",
            "O que observar": "No gráfico, a quantidade de A diminui e a de B aumenta na mesma medida. A queda é rápida no "
                              "começo e lenta depois, porque sobra cada vez menos A para reagir. No gráfico da velocidade, "
                              "a reação vai perdendo força.",
        },
        "palavras": {
            "Concentração (mol/L)": "quanto de uma substância há em cada litro de mistura. Mol é uma forma que os "
                                    "químicos usam para contar partículas muito pequenas.",
            "Reagente e produto": "a substância que se transforma (A) e a que se forma (B).",
            "Meia-vida": "o tempo que leva para sobrar metade da substância do começo.",
        },
    },
    "arr": {
        "resumo": "Por que a comida dura mais na geladeira? Porque o frio deixa as reações químicas mais lentas. Veja "
                  "quanto a temperatura muda a velocidade de uma reação.",
        "blocos": {
            "O que é": "Para reagir, as partículas precisam se chocar com força suficiente para vencer uma barreira de "
                       "energia. No calor, elas se movem mais rápido, e mais choques vencem a barreira. Por isso a reação "
                       "acelera.",
            "No dia a dia": "A comida estraga mais devagar na geladeira, o leite azeda mais rápido no verão e o bolo "
                            "assa no forno quente. Tudo isso é a temperatura mudando a rapidez das reações.",
            "Como experimentar": "Escolha uma situação pronta, como dia frio ou dia quente, ou ajuste a temperatura, o "
                                 "tamanho da barreira de energia e quantas tentativas de reação acontecem por segundo. "
                                 "Depois selecione **Executar**.",
            "O que observar": "O gráfico compara a rapidez em cada temperatura com a da temperatura escolhida: o valor 2 "
                              "quer dizer o dobro. A curva sobe cada vez mais depressa. Em Interpretação científica, o "
                              "gráfico de Arrhenius usa uma escala especial em que tudo vira uma reta. Quanto mais "
                              "inclinada a reta, maior a barreira de energia.",
        },
        "palavras": {
            "Kelvin (K)": "uma escala de temperatura usada na ciência. Para converter, some 273 aos graus Celsius: "
                          "25 °C são cerca de 298 K.",
            "Energia de ativação": "a barreira de energia que as partículas precisam vencer para reagir.",
            "Constante de velocidade (k)": "um número que diz com que rapidez a reação acontece.",
        },
    },
    "dil": {
        "resumo": "Pôr água em um suco forte deixa ele mais fraco. Mas quanto? Descubra como calcular a força de uma "
                  "mistura e o que acontece ao juntar duas soluções.",
        "blocos": {
            "O que é": "Uma solução é uma mistura em que algo está dissolvido em um líquido, como o açúcar na água. A "
                       "concentração diz quanto há dessa coisa em cada litro. Ao pôr mais água, a quantidade dissolvida "
                       "é a mesma, mas fica espalhada em mais líquido.",
            "No dia a dia": "Diluir um suco concentrado, preparar soro caseiro, misturar produto de limpeza com água "
                            "seguindo o rótulo. Em todos, a mistura fica mais fraca do que o começo.",
            "Como experimentar": "Escolha uma situação pronta ou ajuste a concentração e o volume da solução do começo, "
                                 "a concentração do líquido que você vai acrescentar (zero para água pura) e quanto "
                                 "acrescentar. Depois selecione **Executar**.",
            "O que observar": "A linha mostra a concentração da mistura para cada quantidade acrescentada, e o ponto é a "
                              "sua mistura. Com água pura, a mistura fica cada vez mais fraca, mas nunca chega a zero. "
                              "Misturando duas soluções, o resultado fica sempre entre as duas.",
        },
        "palavras": {
            "Solução": "uma mistura em que algo está dissolvido em um líquido.",
            "Concentração (mol/L)": "quanto do que está dissolvido há em cada litro da mistura.",
            "Volume (mL)": "a quantidade de líquido, em mililitros. Um litro tem 1.000 mL.",
        },
    },
    "fib": {
        "resumo": "Comece com 0 e 1 e some sempre os dois últimos números: 1, 2, 3, 5, 8, 13... Essa sequência esconde um "
                  "número especial, o número de ouro.",
        "blocos": {
            "O que é": "Uma sequência é uma lista de números que segue uma regra. Na de Fibonacci, cada número é a soma "
                       "dos dois anteriores. Se você dividir um número pelo anterior, o resultado chega cada vez mais "
                       "perto de 1,618, o número de ouro.",
            "No dia a dia": "Números da sequência aparecem na contagem das espirais de sementes de muitos girassóis e de "
                            "pinhas. Não em todos: é uma tendência, não uma regra da natureza.",
            "Como experimentar": "Escolha uma situação pronta ou troque os dois primeiros números e quantos números "
                                 "calcular. Depois selecione **Executar**. Experimente começar com números quaisquer.",
            "O que observar": "Os quadrados de Fibonacci mostram cada número como o lado de um quadrado, e eles se "
                              "encaixam em espiral. No gráfico das divisões, a linha balança e depois se fixa perto de "
                              "1,618, qualquer que seja o começo, desde que os números sejam positivos.",
        },
        "palavras": {
            "Sequência": "uma lista de números que segue uma regra.",
            "Termo": "cada número da sequência.",
            "Número de ouro (φ)": "o número 1,618..., que aparece ao dividir um termo pelo anterior.",
        },
    },
    "fra": {
        "resumo": "Um fractal é uma figura em que cada pedacinho, visto de perto, lembra a figura inteira. Crie fractais "
                  "famosos repetindo uma regra simples muitas vezes.",
        "blocos": {
            "O que é": "Um fractal é uma figura que se repete dentro de si mesma: ao ampliar um pedaço, aparecem formas "
                       "parecidas com o todo, de novo e de novo. Muitos fractais nascem de uma regra simples repetida "
                       "muitas vezes pelo computador.",
            "No dia a dia": "Uma folha de samambaia é feita de folhinhas que parecem samambaias pequenas. O brócolis, os "
                            "galhos de uma árvore, os raios e o contorno de um litoral lembram fractais.",
            "Como experimentar": "Escolha uma figura: o conjunto de Mandelbrot, o conjunto de Julia ou o triângulo de "
                                 "Sierpinski. Depois mude quantas vezes repetir a regra, quanto ampliar ou quantos "
                                 "recortes fazer, e selecione **Executar**. Cada controle diz se muda ou não a figura "
                                 "escolhida.",
            "O que observar": "No triângulo de Sierpinski, cada recorte tira o triângulo do meio de cada triângulo, e a "
                              "figura fica cheia de buracos. No Mandelbrot e no Julia, a cor de cada ponto mostra quantas "
                              "repetições foram feitas até o número dele crescer sem parar. Os "
                              "pontos que nunca disparam formam a figura principal. Amplie e veja surgirem novos detalhes.",
        },
        "palavras": {
            "Fractal": "uma figura em que as partes se parecem com o todo, em vários tamanhos.",
            "Iteração": "repetir a mesma regra muitas vezes, usando cada resultado na vez seguinte.",
            "Número complexo": "um número com duas partes, que pode ser desenhado como um ponto em um plano. Cada ponto "
                               "da imagem de Mandelbrot ou de Julia é um desses números.",
            "Autossimilaridade": "quando a parte se parece com o todo.",
        },
    },
    "cha": {
        "resumo": "Uma conta simples, repetida muitas vezes, pode dar resultados que parecem sorteados. Veja como uma "
                  "pequena mudança no começo leva a um final completamente diferente.",
        "blocos": {
            "O que é": "Caos, na matemática, não é bagunça: é quando uma regra exata dá resultados quase impossíveis de "
                       "prever, porque uma diferença minúscula no começo vai crescendo a cada passo. A conta deste "
                       "experimento imita uma população que muda de um ano para o outro.",
            "No dia a dia": "A previsão do tempo é o exemplo mais conhecido: por isso ela é boa para os próximos dias, "
                            "mas não para daqui a um mês. O caminho de uma folha levada pelo vento também é assim.",
            "Como experimentar": "Escolha uma situação pronta, como estável, vai e volta ou caos, ou ajuste o ritmo de "
                                 "reprodução, o valor do começo e quantos passos calcular. Depois selecione **Executar**.",
            "O que observar": "No primeiro gráfico, veja se o valor se fixa em um número, pula entre dois ou quatro "
                              "valores ou não se repete nunca. O diagrama de bifurcação mostra todos os ritmos de uma vez: "
                              "à esquerda a linha é única, depois se divide em duas, em quatro, e por fim vira uma nuvem, "
                              "que é o caos.",
        },
        "palavras": {
            "Ritmo de reprodução (r)": "o número que controla a conta. Pequenas mudanças nele mudam todo o comportamento.",
            "Passo": "cada vez que a conta é repetida, como um ano que passa.",
            "Bifurcação": "o ponto em que um caminho se divide em dois.",
        },
    },
}
