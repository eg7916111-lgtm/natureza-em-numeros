import json
from pathlib import Path
import streamlit as st
from components.theme import AREA

def setup():
    css = Path(__file__).parent.parent.joinpath("assets/style.css").read_text(encoding="utf-8")
    st.html(f"<style>{css}</style>")
    st.html('<div class="wordmark">Natureza em Números</div>')

def section(title):
    st.header(title, anchor=False)

def area_tag(name):
    st.html(f'<div class="area-tag"><i style="background:{AREA[name]}"></i>{name}</div>')

def footer():
    st.html('<footer class="site-footer">Natureza em Números. A matemática que existe nas coisas do dia a dia.</footer>')

def chips(values, strong=()):
    st.html('<div class="chips">' + "".join(f'<span{" class=on" if v in strong else ""}>{f'{v:,}'.replace(',', '.') if isinstance(v, int) else v}</span>' for v in values) + "</div>")

def scroll_top(mark):
    """Leva a página para o começo quando a marca muda."""
    with st.container(key="story_top"):
        st.iframe(f"<script>/* {mark} */const m=parent.document.querySelector('[data-testid=\"stMain\"]');"
                  "for(const t of [0,150,400])setTimeout(()=>m&&m.scrollTo(0,0),t)</script>", height=1, tab_index=-1)

def story_step(title, step, total=5):
    st.caption(f"{title} · Parte {step} de {total}")
    scroll_top(f"{title} {step}")

FULL = """<style>
#box{position:relative}
#fs{position:absolute;top:12px;right:12px;z-index:5;font:600 15px Inter,"Segoe UI",sans-serif;color:#F3E9D2;background:rgba(14,42,48,.72);
 border:1px solid #4D8877;border-radius:10px;padding:8px 14px;min-height:0;cursor:pointer;backdrop-filter:blur(4px);transition:background .2s,border-color .2s}
#fs:hover{background:rgba(14,42,48,.92);border-color:#F0C987}
body.full{display:flex;flex-direction:column;height:100vh;padding:18px 28px;background:#0E2A30}
body.full #box{flex:1;height:auto !important}
body.full #bar{min-height:110px}
body.full #count{font-size:40px}
body.full #sub{font-size:24px}
body.full #fs{font-size:20px;padding:10px 18px}
body.full #bar button{font-size:22px;padding:14px 26px}
</style>
<script>
(()=>{const box=document.getElementById('box'),fe=window.frameElement;let pd;try{pd=parent.document}catch(e){}
 if(!box||!fe||!pd||!fe.requestFullscreen)return;
 const b=document.createElement('button');b.id='fs';b.type='button';box.appendChild(b);
 const upd=()=>{const on=pd.fullscreenElement===fe;document.body.classList.toggle('full',on);b.textContent=on?'\u2715  Sair da tela cheia':'\u26F6  Tela cheia'};
 b.onclick=()=>{pd.fullscreenElement?pd.exitFullscreen():fe.requestFullscreen().catch(()=>{})};
 addEventListener('resize',upd);upd()})();
</script>"""


def show_scene(path, data, height):
    """Mostra uma cena animada com o botão de tela cheia."""
    html = path.read_text(encoding="utf-8").replace("/*DATA*/{}", json.dumps(data))
    st.iframe(html + FULL, height=height)
