"""Presentación del proyecto sobre la plantilla de PowerPoint de la UTEC.

Toma la plantilla (no está en el repositorio: es de la universidad), copia de ella los fondos, encabezados y formas
que hacen falta, arma las 13 láminas y quita las láminas de ejemplo.

Uso:  uv run --with python-pptx python scripts/build_deck.py <plantilla.pptx> <salida.pptx>
"""
import copy
import sys
from pathlib import Path

import pandas as pd
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

RAIZ = Path(__file__).resolve().parent.parent
CAP, MAQ = RAIZ / "entrega" / "capturas", RAIZ / "docs" / "img"

CURSO = "Comunicación efectiva y storytelling con datos"
DOCENTES = "David Chira · Martín Alcandré"

NEGRO, CIAN, BLANCO = "231F20", "00A9F0", "FFFFFF"      # plantilla
TXT2, BORDE, CONTEXTO, ROJO = "5C6670", "D5D9DE", "A9B4BF", "D93A3B"   # los mismos del dashboard
CELESTE = "E6F6FE"

prs = Presentation(sys.argv[1])
TPL = list(prs.slides)                     # láminas de ejemplo: solo sirven de fuente
N_TPL = len(TPL)


# ------------------------------------------------------------------ utilidades
def copiar(origen, destino, ids):
    """Copia formas de una lámina de la plantilla (con sus imágenes) y devuelve las nuevas, en el orden de `ids`."""
    nuevas = []
    for i in ids:
        sh = next(x for x in origen.shapes if x.shape_id == i)
        el = copy.deepcopy(sh._element)
        for blip in el.iter(qn("a:blip")):
            rid = blip.get(qn("r:embed"))
            if rid:
                blip.set(qn("r:embed"), destino.part.relate_to(origen.part.related_part(rid),
                                                               origen.part.rels[rid].reltype))
            for ext in blip.findall(qn("a:extLst")):      # versiones alternas (svg) que no se copian
                blip.remove(ext)
        destino.shapes._spTree.append(el)
        nuevas.append(destino.shapes[-1])
    return nuevas


def poner(sh, texto, tam=None):
    """Cambia el texto de un cuadro de la plantilla sin perder su formato."""
    tf = sh.text_frame
    for p in list(tf.paragraphs)[1:]:
        p._p.getparent().remove(p._p)
    p = tf.paragraphs[0]
    for r in list(p.runs)[1:]:
        r._r.getparent().remove(r._r)
    p.runs[0].text = texto
    if tam:
        p.runs[0].font.size = Pt(tam)


def caja(sh, x=None, y=None, w=None, h=None):
    for k, v in (("left", x), ("top", y), ("width", w), ("height", h)):
        if v is not None:
            setattr(sh, k, Inches(v))


def como_titulo(sh):
    """Marca el cuadro como título de la lámina, para el esquema y los lectores de pantalla."""
    el = sh._element
    el.nvSpPr.cNvSpPr.attrib.pop("txBox", None)
    nv = el.nvSpPr.nvPr
    nv.insert(0, nv.makeelement(qn("p:ph"), {"type": "title"}))
    sh.name = "Título"


def lamina(n_tpl, ids, titulo=None, id_titulo=None, encabezado=True, color_titulo=None):
    s = prs.slides.add_slide(prs.slide_layouts[0])
    origen = TPL[n_tpl - 1]
    formas = dict(zip(ids, copiar(origen, s, ids)))
    if encabezado:
        for sh in formas.values():
            if sh.has_text_frame and sh.text_frame.text in ("AI Fundamentals", "Nombre del curso"):
                poner(sh, CURSO)
            elif sh.has_text_frame and sh.text_frame.text in ("Ph.D. Vicente Machaca Arceda", "Nombre del docente"):
                poner(sh, DOCENTES)
    if titulo:
        t = formas[id_titulo]
        poner(t, titulo, 28)
        caja(t, x=0.73, y=0.94, w=11.6, h=0.64)
        como_titulo(t)
    return s, formas


def contenido(titulo):
    """Lámina blanca con la flecha celeste a la izquierda (lámina 6 de la plantilla)."""
    return lamina(6, [67, 68, 69, 70], titulo, 70)[0]


def texto(s, x, y, w, h, partes, tam=16, color=NEGRO, negrita=False, alinear=PP_ALIGN.LEFT, ancla=MSO_ANCHOR.TOP,
          espacio=0):
    """Cuadro de texto. `partes`: texto, o lista de párrafos; cada párrafo es texto o lista de (texto, opciones)."""
    sh = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = sh.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = ancla
    for i, par in enumerate(partes if isinstance(partes, list) else [partes]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = alinear
        if espacio and i:
            p.space_before = Pt(espacio)
        for t, o in (par if isinstance(par, list) else [(par, {})]):
            r = p.add_run()
            r.text = t
            r.font.name = "Calibri"
            r.font.size = Pt(o.get("tam", tam))
            r.font.bold = o.get("negrita", negrita)
            r.font.color.rgb = RGBColor.from_string(o.get("color", color))
    return sh


def forma(s, tipo, x, y, w, h, relleno, linea=None):
    sh = s.shapes.add_shape(tipo, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = RGBColor.from_string(relleno)
    if linea:
        sh.line.color.rgb = RGBColor.from_string(linea)
        sh.line.width = Pt(1)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def imagen(s, ruta, x, y, w, alt, borde=True):
    pic = s.shapes.add_picture(str(ruta), Inches(x), Inches(y), width=Inches(w))
    pic._element.nvPicPr.cNvPr.set("descr", alt)
    if borde:
        pic.line.color.rgb = RGBColor.from_string(BORDE)
        pic.line.width = Pt(0.75)
    return pic


def notas(s, t):
    s.notes_slide.notes_text_frame.text = t


# ------------------------------------------------------------------ 1. Portada
s, f = lamina(1, [17, 18, 20, 19, 22, 21], encabezado=False)
poner(f[18], "El precio de no construir a tiempo")
caja(f[18], w=5.6)
como_titulo(f[18])
poner(f[20], "Congestión de la transmisión eléctrica en el Perú, 2020–2026", 20)
caja(f[20], x=0.54, y=1.8, w=5.9, h=0.8)
s.shapes._spTree.remove(f[19]._element)
texto(s, 0.64, 3.0, 5.0, 0.8, "S/ 298 millones", 44, ROJO, True)
texto(s, 0.64, 3.8, 4.7, 0.7, "le costó la congestión a la demanda del norte en 2026 (estimado, enero a noviembre)", 16, TXT2)
caja(f[22], x=0.54, y=4.75, w=4.9, h=0.7)
poner(f[22], CURSO, 14)
texto(s, 0.64, 5.4, 4.6, 0.3, DOCENTES, 14)
notas(s, "Persona 1. Empezar con la cifra, no con la agenda: «Este año, un problema que casi nadie ve le costó al norte unos "
         "298 millones de soles.» Luego la analogía de la carretera que se llena.")

# ------------------------------------------------------------------ 2. La congestión en una imagen
s = contenido("Si la línea se llena, cada zona paga un precio distinto")
for x, zona, precio, barra, frase, col in [
        (0.83, "Centro y sur", "99", "Lima (Santa Rosa 220 kV)", "Sobra energía barata", NEGRO),
        (8.0, "Norte", "301", "Trujillo 220 kV", "Falta energía barata", ROJO)]:
    texto(s, x, 2.15, 3.5, 0.45, zona, 24, NEGRO, True)
    texto(s, x, 2.6, 3.5, 1.25, precio, 80, col, True)
    texto(s, x, 3.95, 3.5, 0.7, ["S/ por MWh", barra], 16, TXT2)
    texto(s, x, 5.0, 3.5, 0.4, frase, 18, NEGRO, True)
tubo = forma(s, MSO_SHAPE.RIGHT_ARROW, 3.75, 2.75, 3.95, 1.1, ROJO)
tf = tubo.text_frame
tf.margin_top = tf.margin_bottom = 0
tf.vertical_anchor = MSO_ANCHOR.MIDDLE
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
r = p.add_run()
r.text = "Línea llena"
r.font.size, r.font.bold, r.font.name = Pt(20), True, "Calibri"
r.font.color.rgb = RGBColor.from_string(BLANCO)
texto(s, 3.75, 3.95, 3.7, 0.4, "Carabayllo–Chimbote 500 kV", 16, TXT2, alinear=PP_ALIGN.CENTER)
texto(s, 0.83, 6.35, 10.4, 0.4, "Costo marginal promedio de mayo de 2026. Fuente: COES.", 12, TXT2)
notas(s, "Persona 1. Analogía de la carretera. En mayo de 2026 la misma energía costó 99 soles por MWh en Lima y 301 en "
         "Trujillo: la línea entre ambas estaba llena. El centro sale con componente negativo y el norte con positivo; "
         "es la misma línea vista desde los dos lados.")

# ------------------------------------------------------------------ 3. Dataset
s = contenido("Cinco fuentes del COES, de enero de 2020 a noviembre de 2026")
fuentes = [("121 248", "medias horas de precios en 266 barras", "Costos marginales"),
           ("2 531", "días de demanda del norte, centro y sur", "Informe diario (IEOD)"),
           ("14 817", "desconexiones, recierres y otros eventos", "Eventos relevantes"),
           ("163", "obras de transmisión integradas a la red", "Obras de transmisión"),
           ("268", "unidades de generación en operación comercial", "Centrales nuevas")]
bandera = 367                                  # banderita celeste de la lámina 24 de la plantilla
for i, (n, d, fte) in enumerate(fuentes):
    x = 0.83 + i * 2.15
    b = copiar(TPL[23], s, [bandera])[0]
    caja(b, x=x, y=2.3)
    texto(s, x, 2.85, 2.0, 0.7, n, 36, NEGRO, True)
    texto(s, x, 3.55, 1.85, 1.2, d, 16, TXT2)
    pie = forma(s, MSO_SHAPE.RECTANGLE, x, 4.85, 1.97, 0.5, NEGRO)
    pie.text_frame.margin_left = pie.text_frame.margin_right = Inches(0.05)
    p = pie.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = fte
    r.font.size, r.font.name = Pt(13), "Calibri"
    r.font.color.rgb = RGBColor.from_string(BLANCO)
texto(s, 0.83, 6.35, 10.4, 0.4, "Portal público del COES. Diciembre de 2026 todavía no tiene reporte final.", 12, TXT2)
notas(s, "Persona 1. Es el contenido del dataset que pide el entregable. Barra = punto de conexión de la red. Media hora = "
         "unidad del mercado: 48 al día durante 83 meses.")

# ------------------------------------------------------------------ 4. El costo marginal
s = contenido("El precio en una barra suma energía y congestión")
d = pd.read_csv(RAIZ / "data" / "processed" / "cmg_mensual_barra.csv")
d = d[(d["barra"] == "TRUJILLO 220") & (d["anio_mes"] >= "2026")].sort_values("anio_mes")
datos = CategoryChartData()
datos.categories = ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov"][:len(d)]
datos.add_series("Energía", [round(v, 1) for v in d["ener_prom"]])
datos.add_series("Congestión", [round(v, 1) for v in d["cong_prom"]])
texto(s, 0.83, 1.75, 10.5, 0.4, "Costo marginal en Trujillo 220 kV, 2026 (S/ por MWh)", 16, TXT2)
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED, Inches(0.7), Inches(2.15), Inches(7.5), Inches(4.75), datos)
gf._element.nvGraphicFramePr.cNvPr.set("descr", "Columnas apiladas por mes de 2026 en Trujillo 220 kV: en mayo, 137 de "
                                                "energía y 164 de congestión.")
ch = gf.chart
ch.font.size, ch.font.name = Pt(13), "Calibri"
ch.font.color.rgb = RGBColor.from_string(TXT2)
ch.has_legend, ch.legend.position, ch.legend.include_in_layout = True, XL_LEGEND_POSITION.TOP, False
ch.plots[0].gap_width, ch.plots[0].overlap = 45, 100
for serie, c in zip(ch.plots[0].series, (CONTEXTO, ROJO)):
    serie.format.fill.solid()
    serie.format.fill.fore_color.rgb = RGBColor.from_string(c)
for serie, c in zip(ch.plots[0].series, (NEGRO, BLANCO)):     # solo se rotula mayo
    dl = serie.points[4].data_label
    dl.position = XL_LABEL_POSITION.CENTER
    tf = dl.text_frame
    tf.text = f"{list(serie.values)[4]:.0f}"
    rr = tf.paragraphs[0].runs[0]
    rr.font.size, rr.font.bold = Pt(13), True
    rr.font.color.rgb = RGBColor.from_string(c)
va = ch.value_axis
va.major_gridlines.format.line.color.rgb = RGBColor.from_string("E5E7EA")
va.format.line.fill.background()
va.maximum_scale, va.major_unit = 500, 100
ch.category_axis.format.line.color.rgb = RGBColor.from_string(BORDE)
for y, t, c, dd in [(2.35, "Congestión positiva", ROJO, "La energía no llega: la zona paga más."),
                    (3.5, "Congestión negativa", NEGRO, "La energía queda atrapada: la zona paga menos."),
                    (4.65, "Hora con congestión", NEGRO, "Alguna barra del país con 1 S/./MWh o más.")]:
    texto(s, 8.55, y, 3.1, 1.0, [[(t, {"negrita": True, "tam": 18, "color": c})], dd], 15, TXT2, espacio=2)
notas(s, "Persona 1. Costo marginal = energía + congestión. La parte gris es casi igual en todo el país; la roja aparece "
         "cuando una línea se llena. En mayo más de la mitad del precio de Trujillo fue congestión (164 de 301). El "
         "sobrecosto que veremos es una estimación: congestión × energía consumida. No es cifra oficial.")

# ------------------------------------------------------------------ 5. Preguntas
s = contenido("Seis preguntas guiaron el análisis")
filas = [("¿Cuánto ha crecido la congestión entre 2020 y 2026?", "1. Exploración · H1"),
         ("¿En qué barras y corredores se concentra?", "1. Exploración · 2. Detalle · H1"),
         ("¿Cuánto encarece la energía para cada zona?", "1. Exploración · H2 · H3 · H5"),
         ("¿Se relaciona con las fallas en la red troncal?", "1. Exploración · 3. Fallas"),
         ("¿Qué pasó con la generación nueva y las obras de transmisión?", "1. Exploración · H4"),
         ("¿En qué meses y horas aparece?", "1. Exploración · H3")]
anchos = [0.65, 6.65, 3.3]
gf = s.shapes.add_table(len(filas) + 1, 3, Inches(0.83), Inches(1.9), Inches(sum(anchos)), Inches(0.62 * 7))
tabla = gf.table
tbl_pr = gf._element.graphic.graphicData.tbl.tblPr
tbl_pr.find(qn("a:tableStyleId")).text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"    # sin estilo: se pinta celda a celda
for j, a in enumerate(anchos):
    tabla.columns[j].width = Inches(a)
for i, fila in enumerate([("", "Pregunta", "Pestaña que la responde")] +
                         [(str(k + 1), *q) for k, q in enumerate(filas)]):
    tabla.rows[i].height = Inches(0.62)
    for j, t in enumerate(fila):
        c = tabla.cell(i, j)
        c.vertical_anchor = MSO_ANCHOR.MIDDLE
        c.margin_left = c.margin_right = Inches(0.12)
        c.fill.solid()
        c.fill.fore_color.rgb = RGBColor.from_string(NEGRO if i == 0 else (CELESTE if i % 2 else BLANCO))
        p = c.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.CENTER if j == 0 else PP_ALIGN.LEFT
        r = p.add_run()
        r.text = t
        r.font.name, r.font.size, r.font.bold = "Calibri", Pt(17 if j < 2 else 15), i == 0 or j == 0
        r.font.color.rgb = RGBColor.from_string(BLANCO if i == 0 else (TXT2 if j == 2 else NEGRO))
notas(s, "Persona 1. Son las preguntas de quien planifica la transmisión: cuánto cuesta no construir a tiempo, dónde y "
         "cuándo. Cada una tiene al menos un gráfico.")

# ------------------------------------------------------------------ 6. Maqueta del exploratorio
s = contenido("Maqueta: cada gráfico responde una pregunta")
imagen(s, MAQ / "maqueta_exploratorio.png", 0.83, 1.8, 10.65,
       "Maqueta del dashboard exploratorio: filtros de año y corredor, cinco tarjetas, horas por mes, barras clave, MW "
       "nuevos por año y mapa de calor por hora; cada caja lleva el número de la pregunta que responde.", borde=False)
notas(s, "Persona 1. P1 a P6 son las preguntas de la lámina anterior. Las formas son ilustrativas. Dos páginas de apoyo: "
         "2. Detalle por barra (P2) y 3. Fallas y congestión (P4).")

# ------------------------------------------------------------------ 7. Maqueta de hallazgos y aclaratorio
s = contenido("Maqueta de los hallazgos y del aclaratorio")
for x, archivo, w, t, alt in [
        (0.83, "maqueta_hallazgo", 5.31, "Hallazgos (H1 a H5)",
         "Maqueta de página de hallazgo: título con la conclusión, tres tarjetas, gráfico principal, detalle y dos "
         "gráficos que muestran el porqué."),
        (6.45, "maqueta_aclaratorio", 5.09, "Aclaratorio (Cierre)",
         "Maqueta del aclaratorio: mensaje y acción arriba, tres cifras y un solo gráfico con el pico anotado.")]:
    texto(s, x, 1.8, 5.2, 0.4, t, 20, NEGRO, True)
    imagen(s, MAQ / f"{archivo}.png", x, 2.35, w, alt, borde=False)
notas(s, "Persona 1. Las cinco páginas de hallazgo repiten la estructura: la conclusión en el título, tres cifras, el "
         "gráfico principal a la izquierda y el porqué a la derecha. En el aclaratorio, los números 1 a 4 son los pasos "
         "del storytelling.")

# ------------------------------------------------------------------ 8. Dashboard exploratorio
s = contenido("Dashboard exploratorio")
imagen(s, CAP / "1. Exploración.png", 0.83, 1.68, 9.75,
       "Captura de la pestaña Exploración: cinco tarjetas, horas con congestión por mes, barras clave, MW nuevos y mapa "
       "de calor por hora.")
notas(s, "Persona 1. Pasar a Power BI. Pestaña 1: tarjetas, la U en las horas por mes, barras más congestionadas, mapa de "
         "calor; filtrar 2026. Pestaña 2: Trujillo 220 ya elegida.")

# ------------------------------------------------------------------ 9. Hallazgos
s, f = lamina(2, [27, 30, 31, 28], "Lo que encontramos", 28)
hall = [("1 030 h", "con congestión en 2026. Vuelve, ahora en la red troncal", BLANCO),
        ("S/ 298 M", "pagó de más el norte en 2026, 8,5 veces lo de 2025", "FF7B7B"),
        ("273 y 259", "S/./MWh en Lima en 2023 y 2026: un precio parecido", BLANCO),
        ("141", "S/./MWh de brecha promedio entre zonas en 2026", BLANCO),
        ("27 y 95", "fallas en may–jun y ene–feb de 2026: no son la causa", BLANCO),
        ("1 548 MW", "eólicos y solares nuevos. Las líneas al norte siguen en obra", BLANCO)]
for i, (n, dd, c) in enumerate(hall):
    x, y = 0.83 + (i % 3) * 3.6, 2.2 + (i // 3) * 2.25
    texto(s, x, y, 3.3, 0.8, n, 44, c, True)
    texto(s, x, y + 0.82, 3.0, 0.9, dd, 17, "E6E6E6")
notas(s, "Persona 1, al pasar a la demo. El orden de las cifras es el de la presentación: H1 (persona 2), H2 y H5 (persona "
         "3), H3 y pregunta 4 (persona 4), H4 y cierre (persona 5). Cada uno maneja sus pestañas.")

# ------------------------------------------------------------------ 10. Los 4 pasos del storytelling
s = contenido("El aclaratorio, en los 4 pasos del storytelling")
X, Y, AN = 0.83, 2.0, 6.7
imagen(s, CAP / "Cierre · Recomendación.png", X, Y, AN,
       "Captura de la pestaña Cierre: título con la acción, tres cifras y columnas del sobrecosto mensual del norte con "
       "2026 en rojo.")
pasos = [("Mensaje y acción", "El título pide algo: acelerar la transmisión al norte", (0.945, 0.045)),
         ("Gráfico adecuado", "Columnas por mes: se ve el salto de mayo y junio", (0.50, 0.62)),
         ("Sin desorden", "Un solo gráfico, sin leyenda, años previos en gris", (0.45, 0.80)),
         ("Atención", "Rojo solo para 2026 y una nota en el pico", (0.575, 0.245))]


def numero(s, x, y, n, d=0.42):
    c = forma(s, MSO_SHAPE.OVAL, x, y, d, d, NEGRO, BLANCO)
    tf = c.text_frame
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = str(n)
    r.font.size, r.font.bold, r.font.name = Pt(16), True, "Calibri"
    r.font.color.rgb = RGBColor.from_string(BLANCO)


for i, (t, dd, (fx, fy)) in enumerate(pasos):
    numero(s, X + AN * fx - 0.21, Y + AN * 9 / 16 * fy - 0.05, i + 1)
    y = 2.0 + i * 1.12
    numero(s, 7.8, y, i + 1)
    texto(s, 8.4, y - 0.02, 3.25, 1.0, [[(t, {"negrita": True, "tam": 18, "color": NEGRO})], dd], 15, TXT2)
notas(s, "Persona 5, después del H4. Recorrer los 4 pasos sobre la pestaña Cierre en Power BI. Frase: «Si alguien ve solo "
         "esta pantalla, en cinco segundos sabe qué pasó y qué proponemos.»")

# ------------------------------------------------------------------ 11. Recomendación (lámina 23 de la plantilla)
ids = [329, 330, 331, 333, 332, 334, 337, 346, 349, 340, 343, 352, 353, 354, 355, 356, 357]
s, f = lamina(23, ids, "Recomendación: acelerar la transmisión hacia el norte", 333)
s.shapes._spTree.remove(f[332]._element)
texto(s, 0.83, 1.95, 10.4, 1.3, [[("S/ 298 millones", {"negrita": True, "tam": 40, "color": ROJO})],
                                 "es la cuenta de un año sin las líneas que estaban previstas"], 20, TXT2)
for k, (i_num, i_txt) in enumerate([(352, 355), (353, 356), (354, 357)]):
    poner(f[i_num], str(k + 1))
    poner(f[i_txt], ["Priorizar las líneas de 500 kV al norte del Plan de Transmisión",
                     "Publicar la fecha prevista y la real de cada obra",
                     "Medir la congestión cada mes con este tablero"][k], 16)
    f[i_txt].text_frame.paragraphs[0].alignment = PP_ALIGN.LEFT
    caja(f[i_txt], w=1.8)
notas(s, "Persona 5. Volver a la cifra de la apertura: «Empezamos con 298 millones. Esa es la cuenta de un año sin las "
         "líneas que estaban previstas.» COYA llegó 20 meses tarde: por eso la acción 2.")

# ------------------------------------------------------------------ 12. Reflexión (lámina 21 de la plantilla)
ids = [278, 279, 280, 284, 285, 286, 290, 291, 292, 293, 294, 295, 296, 297, 287, 288, 289]
s, f = lamina(21, ids)
t = copiar(TPL[5], s, [70])[0]
poner(t, "Cómo trabajamos y qué aprendimos", 28)
caja(t, x=0.73, y=0.94, w=11.0, h=0.64)
como_titulo(t)
for i in (284, 285, 286, 290, 291, 292, 294, 296):     # bloques más bajos, para dejar sitio al título
    caja(f[i], y=2.0, h=4.0)
for i in (293, 295, 297):
    caja(f[i], y=3.83)
refl = [("Un acuerdo", ["Cada uno se hace cargo de sus pestañas.", "Todos usamos el mismo glosario y las mismas cifras."]),
        ("Una diferencia", ["¿Contar la brecha de precios o el sobrecosto?",
                            "La brecha mezcla redes locales: quedó como apoyo."]),
        ("Un aprendizaje", ["Separar el dato de lo que creemos que significa.",
                            "Decir la limitación antes de que la pregunten."])]
for i, (tt, pp) in zip((287, 288, 289), refl):
    x = f[i].left / 914400
    s.shapes._spTree.remove(f[i]._element)
    texto(s, x, 2.3, 2.2, 3.5, [[(tt, {"negrita": True, "tam": 20, "color": NEGRO})]] + pp, 17, NEGRO, espacio=10)
notas(s, "EDITAR CON SU EXPERIENCIA REAL antes de presentar: los textos son un borrador a partir de decisiones del proyecto. "
         "La rúbrica pide ejemplos concretos: quién pidió qué, qué se acordó y cómo se resolvió. Unos 3 minutos entre todos.")

# ------------------------------------------------------------------ 13. Gracias
s, f = lamina(33, [656, 658, 659], encabezado=False)
poner(f[658], "Gracias")
como_titulo(f[658])
texto(s, 0.92, 1.65, 4.5, 0.5, "¿Preguntas?", 24, TXT2)
for i, (n, dd, c) in enumerate([("S/ 298 M", "sobrecosto del norte en 2026", ROJO),
                                ("1 030 h", "con congestión en 2026", NEGRO),
                                ("20 meses", "de retraso del enlace COYA", NEGRO)]):
    texto(s, 0.92, 2.6 + i * 0.95, 2.2, 0.6, n, 30, c, True, ancla=MSO_ANCHOR.MIDDLE)
    texto(s, 3.0, 2.6 + i * 0.95, 1.9, 0.6, dd, 15, TXT2, ancla=MSO_ANCHOR.MIDDLE)
notas(s, "Todos. Si nadie sabe una respuesta: «no lo analizamos». Ver la guía.")

# ------------------------------------------------------------------ quitar las láminas de ejemplo
lst = prs.slides._sldIdLst
for sid in list(lst)[:N_TPL]:
    prs.part.drop_rel(sid.rId)
    lst.remove(sid)
for ext in prs.part._element.findall(qn("p:extLst")):     # secciones de la plantilla que apuntan a láminas quitadas
    prs.part._element.remove(ext)
# identificadores de forma únicos en cada lámina
for s in prs.slides:
    for n, el in enumerate(s._element.iter(qn("p:cNvPr")), start=1):
        el.set("id", str(n))
prs.core_properties.title = "El precio de no construir a tiempo"
prs.core_properties.subject = "Congestión de la transmisión eléctrica en el Perú, 2020–2026"
prs.core_properties.author = ""
prs.core_properties.last_modified_by = ""
prs.save(sys.argv[2])
print("escrito", sys.argv[2], len(prs.slides), "láminas")
