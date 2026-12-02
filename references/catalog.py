"""Somente fontes conferidas em registro bibliográfico, com endereço e data da consulta."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Reference:
    id: str
    abnt: str
    supports: str
    url: str
    checked_on: str

_D = "2026-11-30"
_A = "Acesso em: 30 nov. 2026."

REFERENCES = (
    Reference("bacaer2011", "BACAËR, Nicolas. Verhulst and the logistic equation (1838). In: BACAËR, Nicolas. "
        "**A short history of mathematical population dynamics**. London: Springer, 2011. p. 35-39. "
        "DOI: 10.1007/978-0-85729-115-8_6.", "a origem e a formulação do modelo logístico",
        "https://doi.org/10.1007/978-0-85729-115-8_6", _D),
    Reference("falconer2003", "FALCONER, Kenneth. **Fractal geometry**: mathematical foundations and applications. "
        "[S. l.]: Wiley, 2003. DOI: 10.1002/0470013850.", "os fractais, a iteração e a dimensão fractal",
        "https://doi.org/10.1002/0470013850", _D),
    Reference("fletcher2004", "FLETCHER, Garry. Tidepool # 7 at Race Rocks. **Race Rocks Ecological Reserve**, 15 maio 2004. "
        "Disponível em: https://racerocks.ca/?p=36322. Acesso em: 1 dez. 2026.",
        "a poça de maré que fica saturada de sal", "https://racerocks.ca/?p=36322", "2026-12-01"),
    Reference("flowers2019", "FLOWERS, Paul; THEOPOLD, Klaus; LANGLEY, Richard; ROBINSON, William R. **Chemistry 2e**. "
        "Houston: OpenStax, Rice University, 2019. Disponível em: https://openstax.org/books/chemistry-2e/pages/1-introduction. "
        f"{_A}", "a cinética de primeira ordem, a equação de Arrhenius e a diluição",
        "https://openstax.org/books/chemistry-2e/pages/preface", _D),
    Reference("gieseking2014", "GIESEKING, Elizabeth. **Newton's law of cooling**: an experimental investigation. "
        "Athens, GA: University of Georgia, [2014?]. Disponível em: https://jwilson.coe.uga.edu/EMAT6680Fa2014/Gieseking/"
        "Exploration%2012/Newton's%20Law%20of%20Cooling.htm. Acesso em: 1 dez. 2026.",
        "as temperaturas medidas na água que esfria", "https://jwilson.coe.uga.edu/EMAT6680Fa2014/Gieseking/"
        "Exploration%2012/Newton's%20Law%20of%20Cooling.htm", "2026-12-01"),
    Reference("harris2020", "HARRIS, Charles R. *et al.* Array programming with NumPy. **Nature**, v. 585, "
        "n. 7825, p. 357-362, 2020. DOI: 10.1038/s41586-020-2649-2.", "o cálculo numérico das soluções",
        "https://doi.org/10.1038/s41586-020-2649-2", _D),
    Reference("kermack1927", "KERMACK, William Ogilvy; McKENDRICK, A. G. A contribution to the mathematical theory "
        "of epidemics. **Proceedings of the Royal Society of London. Series A, Containing Papers of a Mathematical "
        "and Physical Character**, v. 115, n. 772, p. 700-721, 1927. DOI: 10.1098/rspa.1927.0118.",
        "a origem dos modelos matemáticos de epidemias por compartimentos",
        "https://doi.org/10.1098/rspa.1927.0118", _D),
    Reference("lotka1920", "LOTKA, Alfred J. Analytical note on certain rhythmic relations in organic systems. "
        "**Proceedings of the National Academy of Sciences**, v. 6, n. 7, p. 410-415, 1920. "
        "DOI: 10.1073/pnas.6.7.410.", "a origem do estudo matemático das oscilações entre espécies",
        "https://doi.org/10.1073/pnas.6.7.410", _D),
    Reference("malthus1798", "MALTHUS, Thomas Robert. **An essay on the principle of population, as it affects "
        "the future improvement of society**: with remarks on the speculations of Mr. Godwin, M. Condorcet, "
        "and other writers. London: J. Johnson, 1798.", "o contexto histórico do crescimento geométrico",
        "https://archive.org/details/essayonprinciple00malt_1", _D),
    Reference("markowsky1992", "MARKOWSKY, George. Misconceptions about the golden ratio. **The College Mathematics "
        "Journal**, v. 23, n. 1, p. 2-19, 1992. DOI: 10.1080/07468342.1992.11973428.",
        "a cautela com alegações sobre a proporção áurea", "https://doi.org/10.1080/07468342.1992.11973428", _D),
    Reference("may1976", "MAY, Robert M. Simple mathematical models with very complicated dynamics. **Nature**, v. 261, "
        "n. 5560, p. 459-467, 1976. DOI: 10.1038/261459a0.", "o mapa logístico e o comportamento caótico",
        "https://doi.org/10.1038/261459a0", _D),
    Reference("moebs2016", "MOEBS, William; LING, Samuel J.; SANNY, Jeff. **University physics volume 1**. Houston: "
        "OpenStax, Rice University, 2016. Disponível em: https://openstax.org/details/books/university-physics-volume-1. "
        f"{_A}", "a descrição do movimento com aceleração constante e das ondas harmônicas",
        "https://openstax.org/books/university-physics-volume-1/pages/preface", _D),
    Reference("murray2002", "MURRAY, J. D. **Mathematical biology**: I. An introduction. 3. ed. New York: "
        "Springer, 2002. (Interdisciplinary Applied Mathematics, v. 17). DOI: 10.1007/b98868.",
        "os modelos contínuos de populações, de predadores e presas e de epidemias", "https://doi.org/10.1007/b98868", _D),
    Reference("plotly", f"PLOTLY. **Plotly Open Source Graphing Library for Python**. {_A}",
        "a construção dos gráficos interativos", "https://plotly.com/python/", _D),
    Reference("streamlit", f"STREAMLIT. **Streamlit documentation**. {_A}",
        "a construção da interface", "https://docs.streamlit.io/", _D),
    Reference("usiglio1849", "USIGLIO, J. **Annales de chimie et de physique**, 3. ser., v. 27, p. 92, 172, 1849 *apud* "
        "CLARKE, Frank Wigglesworth. **The data of geochemistry**. 5. ed. Washington: Government Printing Office, 1924. p. 219-220. "
        "(U.S. Geological Survey Bulletin, 770). Disponível em: https://pubs.usgs.gov/bul/0770/report.pdf. Acesso em: 1 dez. 2026.",
        "o sal que se depositou quando a água do mar evaporou", "https://pubs.usgs.gov/bul/0770/report.pdf", "2026-12-01"),
    Reference("virtanen2020", "VIRTANEN, Pauli *et al.* SciPy 1.0: fundamental algorithms for scientific computing "
        "in Python. **Nature Methods**, v. 17, n. 3, p. 261-272, 2020. DOI: 10.1038/s41592-019-0686-2.",
        "a integração numérica usada na validação", "https://doi.org/10.1038/s41592-019-0686-2", _D),
    Reference("parker2016", "PARKER, Nina; SCHNEEGURT, Mark; TU, Anh-Hue Thi; LISTER, Philip; FORSTER, Brian M. "
        "**Microbiology**. Houston: OpenStax, 2016. Disponível em: https://openstax.org/books/microbiology/pages/"
        "9-1-how-microbes-grow. Acesso em: 1 dez. 2026.", "a divisão das bactérias e as fases do crescimento",
        "https://openstax.org/books/microbiology/pages/9-1-how-microbes-grow", "2026-12-01"),
    Reference("swinton2016", "SWINTON, Jonathan; OCHU, Erinma; THE MSI TURING'S SUNFLOWER CONSORTIUM. Novel Fibonacci "
        "and non-Fibonacci structure in the sunflower: results of a citizen science experiment. **Royal Society Open "
        "Science**, v. 3, n. 5, 160091, 2016. DOI: 10.1098/rsos.160091.",
        "as contagens de espirais em girassóis reais", "https://pmc.ncbi.nlm.nih.gov/articles/PMC4892450/", "2026-12-01"),
    Reference("vogel1979", "VOGEL, Helmut. A better way to construct the sunflower head. **Mathematical Biosciences**, "
        "v. 44, n. 3-4, p. 179-189, 1979. DOI: 10.1016/0025-5564(79)90080-4.",
        "o desenho das sementes com ângulo constante", "https://doi.org/10.1016/0025-5564(79)90080-4", _D),
    Reference("vollmer2009", "VOLLMER, M. Newton's law of cooling revisited. **European Journal of Physics**, v. 30, "
        "n. 5, p. 1063-1084, 2009. DOI: 10.1088/0143-0807/30/5/014.",
        "a lei de resfriamento e seus limites de validade", "https://doi.org/10.1088/0143-0807/30/5/014", _D),
    Reference("volterra1926", "VOLTERRA, Vito. Fluctuations in the abundance of a species considered "
        "mathematically. **Nature**, v. 118, n. 2972, p. 558-560, 1926. DOI: 10.1038/118558a0.",
        "a formulação das flutuações entre espécies que interagem", "https://doi.org/10.1038/118558a0", _D),
)
