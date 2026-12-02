import pandas as pd
import streamlit as st
from components.layout import footer, section
from services.formatting import fmt
from services.validation import run

checks = st.cache_data(show_spinner="Calculando as verificações...")(lambda: run())

STEPS = (
    ("Pesquisa bibliográfica", "As fontes foram localizadas em registros bibliográficos, e os endereços e as datas da "
     "consulta estão na página de referências. Conferir o registro não equivale a ler a obra inteira."),
    ("Seleção dos modelos", "Para cada fenômeno, foi escolhido um modelo com equações, hipóteses e limitações declaradas."),
    ("Formulação computacional", "As equações foram convertidas em funções. Quando há solução exata, ela é usada. Quando não "
     "há, usa-se integração numérica."),
    ("Desenvolvimento do software", "Os modelos são separados da interface, o que permite testá-los isoladamente."),
    ("Validação matemática", "Os resultados são comparados com soluções conhecidas, quantidades conservadas ou um segundo "
     "método numérico. A tabela abaixo é calculada quando esta página é aberta."),
    ("Testes", "Testes automatizados verificam valores conhecidos, limites, entradas inválidas, textos e páginas."),
    ("Análise dos resultados", "As simulações são comparadas com previsões teóricas. Três histórias também usam dados publicados por "
     "outras pessoas: girassol, bebida e poça. Nenhuma medida foi feita neste projeto."),
    ("Documentação", "Decisões, limitações, referências e possíveis melhorias são registradas em documentos do projeto."),
)

def render():
    st.title("Metodologia e validação", anchor=False)
    st.markdown("Como as simulações foram feitas e como se verificou se os cálculos estão certos.")
    for number, (name, text) in enumerate(STEPS, 1):
        section(f"{number}. {name}")
        st.markdown(text)
        if name == "Validação matemática":
            rows = checks()
            good = sum(c.passed for c in rows)
            st.markdown(f"**{good} de {len(rows)} verificações estão dentro da tolerância.**")
            st.dataframe(pd.DataFrame([{
                "Área": c.area, "Simulação": c.simulation, "O que foi verificado": c.quantity, "Referência": c.reference,
                "Esperado": fmt(c.expected, 6), "Calculado": fmt(c.obtained, 6), "Erro": fmt(c.error, 1),
                "Tolerância": fmt(c.tolerance, 1), "Situação": "dentro" if c.passed else "FORA"} for c in rows]),
                hide_index=True)
            st.caption("O erro é relativo ao valor esperado, ou absoluto quando o esperado é zero. Validar os cálculos mostra "
                       "que o programa resolve as equações, e não que as equações descrevem toda a realidade.")
    footer()
