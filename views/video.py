from base64 import b64encode
from pathlib import Path
import streamlit as st
from components.layout import footer, scroll_top
from services.sunflower import COUNTED, FIBONACCI
from views.registry import go

FILM = Path(__file__).parent.parent / "media" / "curta.mp4"
SCENES = (
    ("0:09", "Fibonacci no girassol", "As sementes formam **34** espirais para um lado e **55** para o outro: dois números seguidos da sequência."),
    ("0:36", "A samambaia", "Cada parte da folha se parece com a folha inteira. A matemática chama isso de **fractal**."),
    ("0:46", "As ondas do mar", "A curva **seno** acompanha o sobe e desce de uma onda."),
    ("0:57", "As bactérias", "Uma vira duas, duas viram quatro. O número **dobra** a cada divisão, enquanto há comida de sobra."),
    ("1:09", "A poça de mar", "A água seca e o sal fica. Com **metade** da água, ela está **2 vezes** mais salgada. Com cerca de um décimo da água, surgem os cristais."),
)

def _cover():
    """Mostra uma imagem do filme no lugar da tela preta, antes de tocar."""
    image = b64encode(FILM.with_name("capa.jpg").read_bytes()).decode()
    with st.container(key="curta_capa"):
        st.iframe(f"<script>const put=()=>{{const v=parent.document.querySelector('.st-key-curta video');"
                  f"if(!v||v.dataset.capa)return;v.dataset.capa=1;if(!v.paused||v.currentTime>0)return;"
                  f"v.style.background='center/cover url(data:image/jpeg;base64,{image})';v.style.objectPosition='-9999px 0';"
                  "const off=()=>{if(v.paused&&v.currentTime==0)return;v.style.objectPosition='';v.style.background='';};"
                  "for(const e of ['play','seeked','timeupdate'])v.addEventListener(e,off)};for(const t of [0,200,800,2000])setTimeout(put,t)</script>", height=1, tab_index=-1)

def render():
    scroll_top("Vídeo")
    st.title("A natureza em números", anchor=False)
    st.markdown("Um curta de **1 minuto e meio** sobre os padrões da natureza e a matemática que os descreve. Tem som: ligue o volume.")
    with st.container(key="curta"):
        st.video(FILM)
    _cover()
    st.caption("Não é uma filmagem: as imagens e os sons foram feitos por contas matemáticas, no computador.")
    go("girassol", "Descobrir Fibonacci no girassol")
    st.header("O que aparece no vídeo", anchor=False)
    for time, title, text in SCENES:
        st.markdown(f"**{time} · {title}.** {text}")
    st.header("Até onde vale", anchor=False)
    st.markdown("O vídeo mostra modelos, que são versões simplificadas da natureza.")
    for line in (f"**Girassol:** nem toda flor segue a sequência. Em {COUNTED} contagens de girassóis reais, {FIBONACCI} deram números de Fibonacci.\n",
                 "**Samambaia:** na folha de verdade, a repetição para depois de algumas vezes.\n",
                 "**Ondas:** o mar soma muitas ondas, e uma curva só não descreve tudo.\n",
                 "**Bactérias:** sem comida ou sem espaço, elas param de dobrar.\n",
                 "**Poça:** a conta vale enquanto todo o sal está dissolvido e não entra nem sai água de outro jeito, como pela chuva ou pelas ondas."):
        st.markdown(line)
    st.caption("Fontes: Swinton e Ochu, 2016 (girassol); Usiglio, 1849, citado por Clarke, 1924 (sal). As referências completas estão em Sobre, na parte para professores e avaliadores.")
    footer()
