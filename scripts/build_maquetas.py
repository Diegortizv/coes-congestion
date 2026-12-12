"""Maquetas (wireframes) del dashboard dibujadas con matplotlib.

Genera tres PNG en docs/img/ que usa la presentación (láminas 6 y 7):
  maqueta_exploratorio.png  dashboard exploratorio, cada visual con la pregunta que responde
  maqueta_hallazgo.png      estructura común de las páginas H1 a H5
  maqueta_aclaratorio.png   página Cierre con los 4 pasos del storytelling

Las formas de los minigráficos son ilustrativas: una maqueta se dibuja antes de
tener los datos. Las únicas cifras reales son las del cierre (S/ 298 M, S/ 224 M y 20 meses).

Uso:  uv run python scripts/build_maquetas.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle, FancyBboxPatch, Rectangle

OUT = Path(__file__).resolve().parent.parent / "docs" / "img"

FOCO, ROJO, GRIS = "#2F3E4E", "#D93A3B", "#5C6670"
CLARO, BORDE, ROSA, BLANCO = "#F3F4F6", "#D5D9DE", "#FCEBEB", "#FFFFFF"
TINTA_SUAVE = "#9AA3AD"   # formas ilustrativas en gris
GRIS_MEDIO = "#B8C0C8"
AZULES = ["#2F3E4E", "#5D7389", "#9DB0C2"]   # tres corredores
ESCALA = ["#FFFFFF", "#DDE2E7", "#B8C0C8", "#8A99A8", "#5D7389"]   # una sola escala de gris

plt.rcParams["font.family"] = ["Calibri", "DejaVu Sans"]
DPI = 200


# ---------------------------------------------------------------- utilidades
def lienzo(w, h):
    """Figura en pulgadas con el origen arriba a la izquierda (como la lámina)."""
    fig = plt.figure(figsize=(w, h), dpi=DPI)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w)
    ax.set_ylim(h, 0)
    ax.axis("off")
    return fig, ax


def caja(ax, x, y, w, h, fill=CLARO, borde=BORDE, lw=1.0, r=0.06, z=1):
    ax.add_patch(FancyBboxPatch((x + r, y + r), w - 2 * r, h - 2 * r,
                                boxstyle=f"round,pad={r}", fc=fill, ec=borde, lw=lw, zorder=z))


def texto(ax, x, y, s, size=10, color=FOCO, bold=False, ha="left", va="top", **kw):
    ax.text(x, y, s, fontsize=size, color=color, fontweight="bold" if bold else "normal",
            ha=ha, va=va, zorder=5, **kw)


def chip(ax, x_der, y, etiquetas):
    """Píldoras con la pregunta que responde el visual, alineadas a la derecha."""
    x = x_der
    for et in reversed(etiquetas):
        w = 0.1 + 0.075 * len(et)
        x -= w
        caja(ax, x, y, w, 0.24, fill=FOCO, borde=FOCO, r=0.11, z=4)
        texto(ax, x + w / 2, y + 0.125, et, size=8.5, color=BLANCO, bold=True, ha="center", va="center")
        x -= 0.06


def panel(ax, x, y, w, h, titulo, preguntas=(), rojo=False):
    caja(ax, x, y, w, h, fill=ROSA if rojo else BLANCO, borde=ROJO if rojo else BORDE, lw=1.2)
    texto(ax, x + 0.14, y + 0.12, titulo, size=10, bold=True, color=ROJO if rojo else FOCO)
    if preguntas:
        chip(ax, x + w - 0.12, y + 0.1, preguntas)
    return x + 0.18, y + 0.48, w - 0.36, h - 0.62   # área del minigráfico


def lineas_texto(ax, x, y, w, n, alto=0.14, sep=0.24, color=GRIS_MEDIO):
    """Renglones grises que representan texto."""
    for i in range(n):
        largo = w * (0.95 if i < n - 1 else 0.6)
        ax.add_patch(Rectangle((x, y + i * sep), largo, alto * 0.55, fc=color, ec="none", zorder=3))


def numero_tarjeta(ax, x, y, w, h, etiqueta, preguntas=(), rojo=False, valor="0 000"):
    caja(ax, x, y, w, h, fill=ROSA if rojo else BLANCO, borde=ROJO if rojo else BORDE, lw=1.2)
    texto(ax, x + 0.12, y + 0.1, etiqueta, size=8.5, color=GRIS)
    texto(ax, x + 0.12, y + h - 0.12, valor, size=18, bold=True, color=ROJO if rojo else FOCO, va="bottom")
    if preguntas:
        chip(ax, x + w - 0.1, y + h - 0.36, preguntas)


def eje_base(ax, x, y, w, h):
    ax.plot([x, x + w], [y + h, y + h], color=GRIS_MEDIO, lw=0.8, zorder=3)


def columnas(ax, x, y, w, h, valores, colores, gap=0.25):
    eje_base(ax, x, y, w, h)
    n = len(valores)
    paso = w / n
    vmax = max(valores)
    for i, (v, c) in enumerate(zip(valores, colores)):
        alto = h * v / vmax
        ax.add_patch(Rectangle((x + i * paso + paso * gap / 2, y + h - alto), paso * (1 - gap), alto,
                               fc=c, ec="none", zorder=3))


# ------------------------------------------------- formas ilustrativas fijas
RNG = np.random.default_rng(7)
MESES = 83   # enero 2020 a noviembre 2026
_t = np.arange(MESES)
_u = 0.55 + 0.45 * np.cos((_t / (MESES - 1)) * np.pi * 1.7)        # forma de U
HORAS_MES = np.clip(_u * (0.7 + 0.6 * RNG.random(MESES)), 0.06, None)
HORAS_MES[-7:-5] *= 2.2                                              # pico mayo-junio 2026


# ------------------------------------------------------- 1. exploratorio
def exploratorio():
    W, H = 12.1, 5.55
    fig, ax = lienzo(W, H)

    # encabezado y filtros en una fila
    caja(ax, 0.05, 0.05, 7.0, 0.62, fill=FOCO, borde=FOCO)
    texto(ax, 0.25, 0.36, "¿Dónde y cuándo se congestiona la red?", size=15, bold=True,
          color=BLANCO, va="center")
    for x, w, et in [(7.2, 2.35, "Año"), (9.7, 2.35, "Corredor")]:
        caja(ax, x, 0.05, w, 0.62, fill=BLANCO, borde=BORDE, lw=1.2)
        texto(ax, x + 0.15, 0.36, f"Filtro: {et}", size=10.5, color=FOCO, va="center")
        texto(ax, x + w - 0.18, 0.36, "▾", size=12, color=GRIS, ha="right", va="center")

    # fila de 5 tarjetas
    tarjetas = [("Horas con congestión", ["P1"]), ("Brecha de precios", ["P3"]),
                ("Costo marginal en Lima", ["P3"]), ("Fallas en la red troncal", ["P4"]),
                ("Pagado de más por el norte", ["P3"])]
    tw = (W - 0.1 - 4 * 0.15) / 5
    for i, (et, p) in enumerate(tarjetas):
        numero_tarjeta(ax, 0.05 + i * (tw + 0.15), 0.82, tw, 0.95, et, p, rojo=(i == 4),
                       valor="S/ 000 M" if i == 4 else "0 000")

    # columnas por mes, 2025-2026 en rojo
    gx, gy, gw, gh = panel(ax, 0.05, 1.92, 7.0, 1.82, "Horas con congestión por mes", ["P1", "P6"])
    colores = [GRIS_MEDIO] * (MESES - 23) + [ROJO] * 23
    columnas(ax, gx, gy, gw, gh - 0.18, HORAS_MES, colores, gap=0.3)
    for i, anio in enumerate(range(2020, 2027)):
        texto(ax, gx + gw * (i * 12 + 6) / MESES, gy + gh - 0.12, str(anio), size=7.5,
              color=GRIS, ha="center")

    # barras clave, color = corredor
    gx, gy, gw, gh = panel(ax, 7.2, 1.92, 4.85, 1.82, "Barras clave más congestionadas", ["P2"])
    largos = [1.0, 0.82, 0.7, 0.55, 0.42, 0.3]
    corredor = [0, 0, 1, 0, 2, 1]
    alto = gh / len(largos)
    for i, (l, c) in enumerate(zip(largos, corredor)):
        lineas_texto(ax, gx, gy + i * alto + alto * 0.3, 0.7, 1)
        ax.add_patch(Rectangle((gx + 0.85, gy + i * alto + alto * 0.15), (gw - 0.85) * l, alto * 0.62,
                               fc=AZULES[c], ec="none", zorder=3))
    texto(ax, gx + gw, gy + gh + 0.02, "color = corredor", size=7.5, color=GRIS, ha="right")

    # MW nuevos por año y tipo
    gx, gy, gw, gh = panel(ax, 0.05, 3.89, 4.85, 1.61, "MW nuevos por año y tipo", ["P5"])
    eje_base(ax, gx, gy, gw, gh - 0.05)
    pilas = [[2, 1, 0], [1, 2, 0.5], [1, 1, 1], [0.5, 1, 2.5], [0.5, 0.5, 3], [1, 0.5, 2.5], [0.5, 0.5, 2]]
    vmax = max(sum(p) for p in pilas)
    paso = gw / len(pilas)
    for i, p in enumerate(pilas):
        base = gy + gh - 0.05
        for v, c in zip(p, AZULES):
            alto = (gh - 0.1) * v / vmax
            ax.add_patch(Rectangle((gx + i * paso + paso * 0.2, base - alto), paso * 0.6, alto,
                                   fc=c, ec=BLANCO, lw=0.8, zorder=3))
            base -= alto

    # mapa de calor barra x hora
    gx, gy, gw, gh = panel(ax, 5.05, 3.89, 7.0, 1.61, "Congestión por barra clave y hora del día", ["P6"])
    filas, cols = 6, 24
    hora = np.arange(cols)
    base = np.exp(-((hora - 19) ** 2) / 10) + 0.6 * np.exp(-((hora - 12) ** 2) / 8)
    cw, ch = (gw - 0.75) / cols, gh / filas
    for f in range(filas):
        lineas_texto(ax, gx, gy + f * ch + ch * 0.3, 0.6, 1)
        intensidad = base * (1 - f * 0.13) + 0.15 * RNG.random(cols)
        for c in range(cols):
            k = int(np.clip(intensidad[c] * 4.2, 0, 4))
            ax.add_patch(Rectangle((gx + 0.75 + c * cw, gy + f * ch), cw * 0.92, ch * 0.88,
                                   fc=ESCALA[k], ec=BORDE if k == 0 else "none", lw=0.4, zorder=3))

    fig.savefig(OUT / "maqueta_exploratorio.png", facecolor=BLANCO)
    plt.close(fig)


# --------------------------------------------------- 2. página de hallazgo
def hallazgo():
    W, H = 6.0, 4.75
    fig, ax = lienzo(W, H)
    caja(ax, 0.03, 0.03, W - 0.06, H - 0.06, fill=CLARO, borde=BORDE)

    texto(ax, 0.2, 0.18, "HALLAZGO n DE 5", size=8.5, bold=True, color=ROJO)
    texto(ax, 0.2, 0.42, "Título que ya dice la conclusión", size=14, bold=True)

    # tres tarjetas con las cifras
    tw = (W - 0.4 - 0.24) / 3
    for i in range(3):
        numero_tarjeta(ax, 0.2 + i * (tw + 0.12), 0.9, tw, 0.78, "Cifra", rojo=(i == 2), valor="000")

    izq, der = 3.45, W - 0.4 - 3.45 - 0.12
    xd = 0.2 + izq + 0.12

    # gráfico principal
    gx, gy, gw, gh = panel(ax, 0.2, 1.8, izq, 1.55, "Principal: responde la pregunta")
    vals = [0.9, 0.75, 0.3, 0.32, 0.55, 0.65, 0.85]
    columnas(ax, gx, gy, gw, gh, vals, [GRIS_MEDIO] * 4 + [ROJO] * 3, gap=0.35)

    # gráfico de detalle
    gx, gy, gw, gh = panel(ax, 0.2, 3.47, izq, 1.1, "Detalle: cuándo o dónde")
    xs = np.linspace(gx, gx + gw, 24)
    forma = np.exp(-((np.arange(24) - 19) ** 2) / 8) + 0.5 * np.exp(-((np.arange(24) - 12) ** 2) / 6)
    ys = gy + gh - gh * (0.1 + 0.75 * forma / forma.max())
    eje_base(ax, gx, gy, gw, gh)
    ax.plot(xs, ys, color=FOCO, lw=1.6, zorder=4)

    # dos gráficos que muestran el porqué
    gx, gy, gw, gh = panel(ax, xd, 1.8, der, 1.55, "El porqué")
    pilas = [(0.2, 0.75), (0.1, 0.7), (0.12, 0.18), (0.2, 0.12), (0.3, 0.28), (0.5, 0.2), (0.6, 0.3)]
    paso_x = gw / len(pilas)
    eje_base(ax, gx, gy, gw, gh)
    for i, (a, b) in enumerate(pilas):
        for base, v, c in [(0, a, ROJO), (a, b, GRIS_MEDIO)]:
            ax.add_patch(Rectangle((gx + i * paso_x + paso_x * 0.17, gy + gh - (base + v) * gh), paso_x * 0.66, v * gh,
                                   fc=c, ec=BLANCO, lw=0.6, zorder=3))
    gx, gy, gw, gh = panel(ax, xd, 3.47, der, 1.1, "Un caso concreto")
    for i, (l, c) in enumerate([(1.0, ROJO), (0.5, GRIS_MEDIO), (0.3, GRIS_MEDIO)]):
        ax.add_patch(Rectangle((gx, gy + i * gh / 3), gw * l, gh / 3 * 0.68, fc=c, ec="none", zorder=3))

    fig.savefig(OUT / "maqueta_hallazgo.png", facecolor=BLANCO)
    plt.close(fig)


# ------------------------------------------------ 3. dashboard aclaratorio
def paso(ax, x, y, n):
    ax.add_patch(Circle((x, y), 0.15, fc=FOCO, ec=BLANCO, lw=1.5, zorder=6))
    ax.text(x, y, str(n), fontsize=9.5, fontweight="bold", color=BLANCO, ha="center", va="center", zorder=7)


def aclaratorio():
    W, H = 5.75, 4.75
    fig, ax = lienzo(W, H)
    caja(ax, 0.03, 0.03, W - 0.06, H - 0.06, fill=CLARO, borde=BORDE)

    # 1. mensaje y acción
    caja(ax, 0.2, 0.2, W - 0.4, 0.88, fill=ROSA, borde=ROJO, lw=1.2)
    texto(ax, 0.38, 0.33, "Acelerar la transmisión hacia el norte", size=13.5, bold=True)
    texto(ax, 0.38, 0.66, "en 2026 la congestión le costó al norte S/ 298 millones", size=10, color=ROJO)
    paso(ax, W - 0.32, 0.32, 1)

    # cifras clave
    for i, (v, et, c) in enumerate([("S/ 298 M", "norte, 2026", ROJO), ("S/ 224 M", "solo mayo–junio", ROJO),
                                    ("20 meses", "retraso de COYA", FOCO)]):
        y = 1.22 + i * 1.13
        caja(ax, 0.2, y, 1.55, 1.07, fill=BLANCO, borde=BORDE, lw=1.2)
        texto(ax, 0.33, y + 0.16, et, size=8.5, color=GRIS)
        texto(ax, 0.33, y + 0.44, v, size=17, bold=True, color=c)

    # 2-4. un solo gráfico
    x0, y0, w0, h0 = 1.88, 1.22, W - 2.08, 3.33
    caja(ax, x0, y0, w0, h0, fill=BLANCO, borde=BORDE, lw=1.2)
    texto(ax, x0 + 0.14, y0 + 0.12, "Sobrecosto mensual del norte", size=10, bold=True)
    gx, gy, gw, gh = x0 + 0.18, y0 + 0.9, w0 - 0.36, h0 - 1.2
    vals = np.r_[0.05 + 0.08 * RNG.random(72), [0.15, 0.2, 0.3, 0.25, 1.0, 0.85, 0.3, 0.25, 0.2, 0.18, 0.15]]
    columnas(ax, gx, gy, gw, gh, vals, [GRIS_MEDIO] * 72 + [ROJO] * 11, gap=0.2)
    pico = gx + gw * 76.5 / len(vals)
    ax.annotate("pico mayo–junio\nCarabayllo–Chimbote 500 kV", xy=(pico - 0.05, gy + 0.05),
                xytext=(gx + gw * 0.42, gy - 0.42), fontsize=8, color=ROJO, ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color=ROJO, lw=0.9), zorder=6)
    texto(ax, gx, gy + gh + 0.06, "2020", size=7.5, color=GRIS)
    texto(ax, gx + gw, gy + gh + 0.06, "2026", size=7.5, color=ROJO, ha="right", bold=True)
    paso(ax, x0 + w0 - 0.25, y0 + 0.25, 2)
    paso(ax, gx + gw * 0.18, gy + gh * 0.55, 3)
    paso(ax, gx + gw * 0.42 - 1.05, gy - 0.42, 4)

    fig.savefig(OUT / "maqueta_aclaratorio.png", facecolor=BLANCO)
    plt.close(fig)


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    exploratorio()
    hallazgo()
    aclaratorio()
    print("Maquetas en", OUT)
