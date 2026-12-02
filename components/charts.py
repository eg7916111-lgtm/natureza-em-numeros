import numpy as np
import plotly.graph_objects as go
from components.theme import CURVES, GRAY, TEXT
from models.waves import TIMES
from services.scales import linear_limits

def _figure(title, y_title):
    fig = go.Figure()
    fig.update_layout(title=dict(text=title, x=0.02, font=dict(family="Manrope, sans-serif", size=16, weight=700)), showlegend=True, separators=",.",
                      paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#163A41",
                      font=dict(family="Inter, sans-serif", color=TEXT), hovermode="x unified",
                      hoverlabel=dict(bgcolor="#0E2A30", bordercolor="#F0C987", font=dict(family="Inter, sans-serif", color=TEXT, size=14)),
                      legend=dict(orientation="h", y=-0.28, font=dict(color=TEXT)), margin=dict(l=16, r=16, t=56, b=16))
    fig.update_xaxes(title_text="Tempo (dias)", gridcolor=GRAY, automargin=True, tickfont=dict(color=TEXT), title_font=dict(color=TEXT))
    fig.update_yaxes(title_text=y_title, tickformat=",", gridcolor=GRAY, automargin=True, tickfont=dict(color=TEXT), title_font=dict(color=TEXT))
    return fig

def _line(fig, t, y, name, index):
    color, dash = CURVES[index]
    fig.add_scatter(x=t, y=y, name=name, mode="lines", line=dict(color=color, dash=dash, width=3),
                    hovertemplate="%{y:,.2f}")

def _pair(s, title, y_title, exp, log):
    fig = _figure(title, y_title)
    if log is not None:
        _line(fig, s.t, log, "Comida limitada", 0)
    _line(fig, s.t, exp, "População" if log is None else "Comida sem fim", 1)
    return fig

def population_figure(s, mode):
    fig = _pair(s, "Quantos animais há a cada dia", "Número de animais", s.exp_n, s.log_n)
    top = linear_limits(s).n
    if mode == "Logarítmica":
        fig.update_yaxes(type="log")
    elif mode == "Ajustada" and top:
        fig.update_yaxes(range=[0, top])
    return fig

def rate_figure(s, mode):
    fig = _pair(s, "Velocidade do crescimento (dN/dt)", "Animais por dia", s.exp_rate, s.log_rate)
    top = linear_limits(s).rate
    if mode != "Completa" and top:
        fig.update_yaxes(range=[min(0, float(s.log_rate.min()) * 1.1), top])
    return fig

def _values(s, model):
    return s.exp_n if model == "exp" else s.log_n

def scenario_figure(items, model):
    fig = _figure("Comparação de cenários", "Número de animais")
    for i, item in enumerate(items):
        if _values(item.result, model) is not None:
            _line(fig, item.result.t, _values(item.result, model), item.name, i)
    return fig

def what_if_figure(before, after, model):
    fig = _figure("Antes e depois da alteração", "Número de animais")
    _line(fig, before.t, _values(before, model), "Antes", 0)
    _line(fig, after.t, _values(after, model), "Depois", 1)
    return fig

def lines_figure(title, x_title, y_title, series):
    fig = _figure(title, y_title)
    fig.update_xaxes(title_text=x_title)
    for index, (name, x, y) in enumerate(series):
        _line(fig, x, y, name, index)
    return fig

def phase_figure(items):
    fig = lines_figure("Coelhos e raposas juntos (diagrama de fase)", "Número de coelhos", "Número de raposas",
                       [(name, r.x, r.y) for name, r in items])
    fig.update_layout(hovermode="closest")
    for index, (name, r) in enumerate(items):
        color, _ = CURVES[index]
        ex, ey = r.equilibrium
        fig.add_scatter(x=[r.x[0]], y=[r.y[0]], mode="markers", name=f"{name}: início",
                        marker=dict(color=color, size=10, symbol="circle"))
        fig.add_scatter(x=[ex], y=[ey], mode="markers", name=f"{name}: equilíbrio",
                        marker=dict(color=color, size=11, symbol="x"))
    return fig

def wave_figure(result, instant):
    names = ("Primeira onda", "Segunda onda", "Soma")
    x = result.x.astype("float32")
    fig = lines_figure("As duas ondas e a soma delas", "Posição (m)", "Altura (m)",
                       [(n, x, y.astype("float32")) for n, y in zip(names, result.at(instant))])
    fig.frames = [go.Frame(name=f"{t:.2f}", data=[go.Scatter(y=y.astype("float32")) for y in result.at(t)])
                  for t in TIMES]
    top = max(0.1, 1.1 * (result.params.a1 + result.params.a2))
    fig.update_yaxes(range=[-top, top], tickformat=",.2~f")
    play = dict(frame=dict(duration=50, redraw=False), transition=dict(duration=0), fromcurrent=True, mode="immediate")
    stop = dict(frame=dict(duration=0, redraw=False), transition=dict(duration=0), mode="immediate")
    fig.update_layout(margin_t=104, hovermode=False, title_y=0.97, title_yanchor="top", updatemenus=[dict(
        type="buttons", direction="left", x=0, xanchor="left", y=1.02, yanchor="bottom", bgcolor="#163A41",
        bordercolor=TEXT, font=dict(color=TEXT), showactive=False, buttons=[
            dict(label="Executar", method="animate", args=[None, play]),
            dict(label="Pausar", method="animate", args=[[None], stop])])])
    return fig

SCALE = [[0, "#F5F7F5"], [0.25, "#A7C7B7"], [0.5, "#4D8877"], [0.8, "#173A4A"], [1, "#101D2C"]]

def _plain(fig):
    fig.update_xaxes(visible=False)
    fig.update_yaxes(visible=False, scaleanchor="x", scaleratio=1)
    fig.update_layout(showlegend=False, margin=dict(l=8, r=8, t=56, b=8), hovermode=False)
    return fig

def escape_figure(result, title):
    fig = _figure(title, "Parte imaginária")
    fig.add_heatmap(x=result.x.astype("float64"), y=result.y.astype("float64"), z=result.counts.astype("int16"),
                    colorscale=SCALE, colorbar=dict(title="Passos", thickness=12, orientation="h", y=-0.22, yanchor="top"),
                    hovertemplate="%{z} passos<extra></extra>")
    fig.update_xaxes(title_text="Parte real", constrain="domain")
    fig.update_yaxes(scaleanchor="x", scaleratio=1, tickformat="~g", constrain="domain")
    fig.update_layout(showlegend=False, hovermode="closest", height=520)
    return fig

def triangles_figure(triangles, title):
    x, y = [], []
    for t in triangles:
        x += [*t[:, 0], t[0, 0], None]
        y += [*t[:, 1], t[0, 1], None]
    fig = _figure(title, "")
    fig.add_scatter(x=x, y=y, mode="lines", fill="toself", fillcolor="#79CDD1", line=dict(width=0.3, color="#79CDD1"))
    return _plain(fig).update_layout(height=520)

def squares_figure(squares):
    fig = _figure("Quadrados de Fibonacci", "")
    for i, (x, y, side) in enumerate(squares):
        color = ("#347F83", "#4D8877", "#477FA7", "#173A4A")[i % 4]
        fig.add_shape(type="rect", x0=x, y0=y, x1=x + side, y1=y + side, fillcolor=color, opacity=0.85,
                      line=dict(color="white", width=1.5))
        if i >= len(squares) - 6:
            fig.add_annotation(x=x + side / 2, y=y + side / 2, text=str(int(side)), showarrow=False,
                               font=dict(color="white", size=14))
    # Os pontos invisíveis fixam a escala dos eixos.
    fig.add_scatter(x=[v for x, _, s in squares for v in (x, x + s)], y=[v for _, y, s in squares for v in (y, y + s)],
                    mode="markers", marker=dict(opacity=0))
    return _plain(fig)

def seeds_figure(x, y):
    fig = _figure("Sementes com esse ângulo", "")
    fig.add_scatter(x=x, y=y, mode="markers", marker=dict(size=6, color="#F0C987"))
    return _plain(fig).update_layout(height=480)

def bars_figure(title, y_title, items):
    fig = _figure(title, y_title)
    fig.add_bar(x=[n for n, _ in items], y=[v for _, v in items], marker_color=[CURVES[i][0] for i in range(len(items))])
    fig.update_xaxes(title_text="Situação", type="category")
    return fig.update_layout(showlegend=False, hovermode="closest")

def bifurcation_figure(r, x, counts, current):
    fig = _figure("Todos os ritmos de uma vez (diagrama de bifurcação)", "Valores visitados")
    fig.add_heatmap(x=r, y=x, z=np.log1p(counts).astype("float32"), showscale=False, hoverinfo="skip",
                    colorscale=[[0, "#163A41"], [0.1, "#347F83"], [0.5, "#79CDD1"], [1, "#F3E9D2"]])
    if r[0] <= current <= r[-1]:
        fig.add_scatter(x=[current, current], y=[0, 1], mode="lines", name="Seu r", line=dict(color="#F0C987", width=2.5))
    fig.update_xaxes(title_text="Ritmo r")
    fig.update_yaxes(tickformat=",.1f")
    return fig.update_layout(height=460, hovermode=False)
