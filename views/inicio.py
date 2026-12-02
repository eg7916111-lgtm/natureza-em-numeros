import math
import streamlit as st
from components.layout import footer
from views.girassol import show
from views.registry import go

AREAS = {
    "Biologia": "Como os animais se multiplicam, convivem e como as doenças se espalham.",
    "Física": "Como as coisas se movem, as ondas se espalham e os objetos esfriam.",
    "Química": "Como as substâncias reagem, o que o calor muda e como se dilui uma mistura.",
    "Matemática": "Os padrões que se repetem na natureza e os que parecem imprevisíveis.",
}
SEEDS = 300
GOLDEN = math.pi * (3 - math.sqrt(5))  # 137,5° em radianos, o mesmo ângulo do girassol


def spiral():
    """Desenho de abertura: as sementes surgem uma a uma, do centro para fora."""
    dots = []
    for k in range(1, SEEDS + 1):
        r, a = 9.2 * math.sqrt(k), k * GOLDEN
        x, y, mix = 170 + r * math.cos(a), 170 + r * math.sin(a), k / SEEDS
        color = "#F0C987" if k % 21 == 0 else f"hsl({168 - 120 * mix:.0f} {38 + 30 * mix:.0f}% {62 - 4 * mix:.0f}%)"
        dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{2.2 + 3.4 * mix:.1f}" fill="{color}" '
                    f'style="animation-delay:{k * 9}ms"/>')
    return ('<style>html,body{margin:0;background:#0E2A30;overflow:hidden}'
            'svg{display:block;width:100%;height:100%}'
            'circle{animation:in .6s cubic-bezier(.2,.8,.2,1) both;transform-box:fill-box;transform-origin:center}'
            'g{animation:spin 140s linear infinite;transform-origin:170px 170px}'
            '@keyframes in{from{opacity:0;transform:scale(0)}}@keyframes spin{to{transform:rotate(360deg)}}'
            '@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>'
            f'<svg viewBox="0 0 340 340" aria-hidden="true"><g>{"".join(dots)}</g></svg>')


def render():
    text, art = st.columns([3, 2], vertical_alignment="center")
    with text:
        st.title("A matemática explica a natureza.", anchor=False)
        st.markdown("A natureza segue **padrões**. Com a matemática, conseguimos descobrir a regra e **prever** o que vai acontecer. Comece por um dos mais famosos: a **sequência de Fibonacci**, escondida no girassol.")
        go("girassol", "Descobrir Fibonacci no girassol")
    with art:
        with st.container(key="hero_art"):
            st.iframe(spiral(), height=340, tab_index=-1)
    show()
    footer()
