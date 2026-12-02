import importlib
import streamlit as st
from views.areas import SIMULATIONS

MENU = ("inicio", "historias", "laboratorio", "video", "sobre")
URLS = {"laboratorio": "experimentos"}
# Cada história: o começo do nome da parte guardada e as respostas da pessoa.
STORIES = {
    "girassol": ("fib", ("fib_resposta",)),
    "bacterias": ("bac", ("bac_padrao", "bac_palpite")),
    "bebida": ("beb", ("beb_padrao", "beb_palpite", "beb_copo")),
    "poca": ("poc", ("poc_padrao", "poc_palpite", "poc_cristal")),
}
PAGES = {
    "inicio": "Início", "historias": "Histórias", "girassol": "Fibonacci no girassol", "bacterias": "Bactérias", "bebida": "Bebida quente", "poca": "Poça de mar", "laboratorio": "Experimentos", "video": "Vídeo", "sobre": "Sobre", "e_se": "E se...?",
    "metodologia": "Metodologia", "glossario": "Glossário", "referencias": "Referências",
}

def build():
    titles = {**PAGES, **{name: title for group in SIMULATIONS.values() for name, (title, _) in group.items()}}
    return {name: st.Page(importlib.import_module(f"views.{name}").render, title=title, url_path=URLS.get(name, name.replace("_", "-")),
                          default=name == "inicio",
                          visibility="visible" if name in MENU else "hidden") for name, title in titles.items()}

def _from_start(name):
    """Faz a história abrir na primeira parte, sem as respostas de antes."""
    if name in STORIES:
        prefix, answers = STORIES[name]
        for key in (f"{prefix}_passo", *answers):
            st.session_state.pop(key, None)

def go(name, label):
    if st.button(label, type="primary", key=f"go_{name}", on_click=_from_start, args=(name,)):
        st.switch_page(st.session_state["_pages"][name])
