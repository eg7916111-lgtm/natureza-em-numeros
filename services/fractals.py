"""Explicações, interpretação e alterações dos fractais."""
from dataclasses import replace
import math
from models.fractals import JULIA, MANDELBROT, SIERPINSKI, Params, Result
from services.formatting import decimal, fmt
from services.interpretation import Finding

PRESETS = {
    "Mandelbrot": Params(MANDELBROT, 80, -0.8, 0.156, 1, 5),
    "Mandelbrot ampliado": Params(MANDELBROT, 300, -0.8, 0.156, 40, 5),
    "Julia em uma peça": Params(JULIA, 120, -0.12, 0.74, 1, 5),
    "Julia em pedaços": Params(JULIA, 120, 0.4, 0.4, 1, 5),
    "Triângulo de Sierpinski": Params(SIERPINSKI, 80, -0.8, 0.156, 1, 5),
}

def options(p: Params) -> dict[str, str]:
    if p.kind == SIERPINSKI:
        return {"depth": "E se o recorte fosse repetido mais ou menos vezes?"}
    out = {"iterations": "E se a regra fosse repetida mais ou menos vezes?"}
    if p.kind == JULIA:
        out["cr"] = "E se o primeiro número da regra mudasse um pouco?"
    return out

def apply(p: Params, kind: str, value: float) -> Params:
    if kind not in options(p):
        raise ValueError("Alteração inválida.")
    if kind == "depth" and 0 <= value <= 8:
        return replace(p, depth=int(value))
    if kind == "iterations" and 1 <= value <= 300:
        return replace(p, iterations=int(value))
    if kind == "cr" and -0.2 <= value <= 0.2:
        return replace(p, cr=p.cr + value)
    raise ValueError("Alteração inválida.")

def compare(before: Result, after: Result) -> float:
    return after.kept - before.kept

def explain(s: Result) -> list[str]:
    p = s.params
    if p.kind == SIERPINSKI:
        return [f"O recorte foi repetido {int(p.depth)} vezes. Restam {decimal(len(s.triangles), 0)} triângulos "
                f"e {decimal(s.kept)}% da área.",
                "Cada pedaço é uma cópia menor da figura inteira: isso se chama autossimilaridade.",
                "Se o recorte continuasse para sempre, a área chegaria a zero."]
    steps = int(p.iterations)
    if p.kind == MANDELBROT:
        return [f"Cada ponto passou pela mesma regra até {steps} vezes. Em {decimal(s.kept)}% deles, o número não fugiu.",
                "A cor mostra quanto tempo cada ponto levou para fugir. Os mais escuros não fugiram.",
                "Ao ampliar a borda, aparecem novos detalhes, parecidos com a figura inteira."]
    whole = ("Com estes números, e nesta quantidade de repetições, a figura parece ter uma peça só." if s.connected else
             "Com estes números, a figura se parte em muitos pedaços.")
    return [whole, f"Cada ponto passou pela mesma regra até {steps} vezes. Em {decimal(s.kept)}% deles, o número não fugiu.",
            "Uma mudança pequena na regra pode mudar a figura inteira."]

def interpret(s: Result) -> list[Finding]:
    p = s.params
    if p.kind == SIERPINSKI:
        return [Finding("count", f"Após {int(p.depth)} iterações há 3ⁿ = {fmt(len(s.triangles), 0)} triângulos, com "
                        f"(3/4)ⁿ = {fmt(s.kept, 2)}% da área."),
                Finding("dimension", f"A dimensão fractal (de similaridade) é ln 3/ln 2 ≈ {decimal(math.log(3) / math.log(2), 4)}.")]
    out = [Finding("kept", f"{fmt(s.kept)}% dos {fmt(s.counts.size, 0)} pontos da janela não escaparam em "
                   f"{int(p.iterations)} iterações. É uma aproximação por cima: pontos que escapariam depois são contados.")]
    if p.kind == MANDELBROT:
        out.append(Finding("rule", "z(n+1) = z(n)² + c, com z(0) = 0 e c igual ao ponto. Se |z| > 2, a órbita escapa."))
    else:
        out.append(Finding("rule", f"z(n+1) = z(n)² + c, com z(0) igual ao ponto e c = {decimal(p.cr, 3)} + ({decimal(p.ci, 3)})i."))
        out.append(Finding("connected" if s.connected else "dust",
                           "A órbita de zero não escapou nas iterações feitas, o que é compatível com um conjunto conexo."
                           if s.connected else "A órbita de zero escapa, portanto o conjunto é totalmente desconexo."))
    return out
