"""Genera el proyecto Power BI (PBIP: modelo TMDL + reporte PBIR) de "El precio de no construir a tiempo".

Páginas:
  1. Exploración        (¿dónde y cuándo se congestiona la red?) — franja de 5 KPIs, 4 gráficos, filtros.
  2. Detalle por barra  (KPIs, línea y tabla mes a mes de una barra elegida).
  H1–H5                 una página por hallazgo de findings.md, para que cada grupo presente la suya:
                        mensaje como título, 3 KPIs, gráfico principal, gráfico de apoyo y, a la derecha, el porqué.
  Cierre                (storytelling: un mensaje, una acción, un gráfico con anotación).

Después de generar: powerbi-report-author validate powerbi/CongestionCOES.Report

Uso:  python scripts/build_pbip.py [--ruta C:\\carpeta\\data\\processed\\]
"""
from __future__ import annotations

import argparse
import json
import shutil
import sys
import uuid
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import pbir_lib as L  # noqa: E402
from pbir_lib import F, lit, color, props  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
OUT = ROOT / "powerbi"
NOMBRE = "CongestionCOES"
SM = OUT / f"{NOMBRE}.SemanticModel"
RP = OUT / f"{NOMBRE}.Report"
BASE_THEME_SRC = ROOT / "scripts" / "Fluent2-CY26SU10.json"
RUTA_DEFECTO = "C:\\ruta\\a\\coes-congestion\\data\\processed\\"

GRIS, FOCO = "#C8CDD2", "#2F3E4E"
CONTEXTO = "#A9B4BF"      # años o meses que no son el foco
ROJO = "#EC4647"          # marcas: el problema (norte, 2026, sobrecosto); tono de la paleta categórica validada
ROJO_TXT = "#C0392B"      # el mismo rojo para texto (contraste suficiente sobre blanco)
# Identidades: tonos de la paleta categórica validada (skill dataviz: banda de luminosidad, croma, CVD y visión
# normal pasan). Norte siempre en rojo, que es el foco de la historia.
CORREDOR_COLOR = {"Norte": "#EC4647", "Lima y centro": "#257DE0", "Costa Ica–Marcona": "#F47230", "Sur": "#00B894",
                  "Oriente": "#6A4CE2", "Otras barras": "#8C8C8C"}
ZONA_COLOR = {"Norte": "#EC4647", "Centro": "#257DE0", "Sur": "#F2A600"}


def tag(*p: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_URL, "coes-congestion/" + "/".join(p)))


# ============================================================== MODELO (TMDL)
# (columna csv, tipo TMDL, formato, oculta, descripción)
TABLAS = {
    "cmg_mes_sistema": ("pbi_cmg_mes_sistema.csv", "Resumen mensual del sistema: congestión y precios (COES, costos marginales revisados).", [
        ("anio_mes", "string", None, True, "Año y mes (AAAA-MM)."),
        ("fecha_mes", "dateTime", "mmm yyyy", True, "Primer día del mes; clave hacia dim_fecha."),
        ("intervalos", "int64", "#,0", True, "Intervalos de 30 min del mes."),
        ("intervalos_cong", "int64", "#,0", True, "Intervalos con congestión significativa (alguna barra con |componente de congestión| >= 1 S/./MWh)."),
        ("horas_congestion", "double", "#,0", True, "Horas con congestión significativa."),
        ("pct_tiempo_congestion", "double", "0.0", True, "% del tiempo con congestión."),
        ("cmg_santa_rosa", "double", "#,0.0", True, "Costo marginal promedio en Santa Rosa 220 kV (barra de referencia, Lima), S/./MWh."),
        ("cmg_prom_barras", "double", "#,0.0", True, "Costo marginal promedio de todas las barras, S/./MWh."),
        ("diferencia_max_min", "double", "#,0.0", True, "Promedio de la diferencia, en cada media hora, entre la barra más cara y la más barata del país (S/./MWh)."),
        ("diferencia_mediana", "double", "#,0.0", True, "Mediana de esa diferencia."),
        ("barras_cong_prom", "double", "#,0.0", True, "Barras con congestión por intervalo, promedio."),
        ("anio", "int64", "0", True, "Año."),
        ("periodo", "string", None, False, "Periodo de la historia: 2020–2024 o 2025–2026."),
    ]),
    "cmg_mes_barra": ("pbi_cmg_mes_barra.csv", "Costos marginales por barra y mes (S/./MWh).", [
        ("anio_mes", "string", None, True, "Año y mes."),
        ("fecha_mes", "dateTime", "mmm yyyy", True, "Primer día del mes; clave hacia dim_fecha."),
        ("barra", "string", None, True, "Barra de transferencia; clave hacia dim_barra."),
        ("cmg_prom", "double", "#,0.0", True, "Costo marginal promedio del mes."),
        ("ener_prom", "double", "#,0.0", True, "Componente de energía promedio."),
        ("cong_prom", "double", "#,0.0", True, "Componente de congestión promedio (negativo = energía atrapada; positivo = zona que paga más)."),
        ("cong_abs_prom", "double", "#,0.0", True, "Promedio del valor absoluto de la congestión."),
        ("pct_int_cong", "double", "0.0", True, "% de intervalos con congestión en la barra."),
        ("horas_congestion", "double", "#,0", True, "Horas con congestión en la barra."),
        ("cmg_min", "double", "#,0.0", True, "Mínimo del mes."),
        ("cmg_p95", "double", "#,0.0", True, "Percentil 95 del mes."),
        ("cmg_max", "double", "#,0.0", True, "Máximo del mes."),
        ("n", "int64", "#,0", True, "Intervalos con dato."),
    ]),
    "cmg_hora_barra": ("pbi_cmg_hora_barra.csv", "Perfil por hora del día de las barras clave (promedio de cada mes).", [
        ("anio_mes", "string", None, True, "Año y mes."),
        ("fecha_mes", "dateTime", "mmm yyyy", True, "Primer día del mes; clave hacia dim_fecha."),
        ("hora", "int64", "0", False, "Hora del día (0-23)."),
        ("barra", "string", None, True, "Barra clave; clave hacia dim_barra."),
        ("cmg_prom", "double", "#,0.0", True, "Costo marginal promedio."),
        ("cong_prom", "double", "#,0.0", True, "Congestión promedio."),
        ("cong_abs_prom", "double", "#,0.0", True, "Congestión absoluta promedio."),
        ("pct_int_cong", "double", "0.0", True, "% de intervalos con congestión."),
        ("cmg_max", "double", "#,0.0", True, "Máximo."),
        ("n", "int64", "#,0", True, "Intervalos."),
    ]),
    "eventos": ("pbi_eventos.csv", "Eventos relevantes del SEIN 2020-2026 (COES).", [
        ("id", "int64", "0", True, "Id del evento en el portal."),
        ("inicio", "dateTime", "dd/mm/yyyy hh:nn", False, "Inicio."),
        ("final", "dateTime", "dd/mm/yyyy hh:nn", False, "Fin."),
        ("fecha", "dateTime", "dd/mm/yyyy", True, "Fecha de inicio; clave hacia dim_fecha."),
        ("hora", "int64", "0", False, "Hora de inicio."),
        ("empresa", "string", None, False, "Empresa titular."),
        ("ubicacion", "string", None, False, "Instalación."),
        ("equipo", "string", None, False, "Equipo."),
        ("equipo_id", "string", None, False, "Ubicación | equipo."),
        ("familia", "string", None, True, "Familia de equipo (export COES)."),
        ("tecnologia", "string", None, False, "Línea, subestación o tipo de central."),
        ("tipo_evento", "string", None, False, "Desconexión, recierre, situación excepcional u otro."),
        ("es_falla", "boolean", None, True, "Desconexión o recierre."),
        ("kv", "double", "#,0", True, "Tensión mencionada (kV)."),
        ("red_troncal", "boolean", None, True, "Tensión >= 220 kV."),
        ("duracion_min", "double", "#,0", True, "Duración en minutos."),
        ("descripcion", "string", None, False, "Descripción del COES."),
    ]),
    "obras": ("pbi_obras_hitos.csv", "Obras de transmisión integradas, centrales nuevas y fechas planificadas de obras clave.", [
        ("fecha", "dateTime", "dd/mm/yyyy", False, "Fecha del hito."),
        ("tipo", "string", None, False, "Transmisión integrada, Central nueva (tipo), Obra planificada u Obra con retraso."),
        ("nombre", "string", None, False, "Proyecto o central."),
        ("empresa", "string", None, False, "Empresa."),
        ("tension_kv", "double", "#,0", True, "Tensión máxima del proyecto."),
        ("potencia_mw", "double", "#,0.0", True, "Potencia efectiva (centrales)."),
        ("fecha_mes", "dateTime", "mmm yyyy", True, "Mes del hito; clave hacia dim_fecha."),
    ]),
    "costo_zona": ("pbi_costo_congestion_zona.csv", "Costo estimado de la congestión para la demanda de cada zona (S/), por mes. Aproximación: congestión promedio por mes y hora en una barra representativa × energía de la zona.", [
        ("anio_mes", "string", None, True, "Año y mes."),
        ("zona", "string", None, False, "Norte, Centro o Sur (áreas operativas del COES)."),
        ("barra_ref", "string", None, False, "Barra representativa de la zona."),
        ("energia_mwh", "double", "#,0", True, "Energía demandada por la zona (MWh)."),
        ("costo_cong_soles", "double", "#,0", True, "Costo estimado de la congestión (S/); negativo = la zona pagó menos."),
        ("costo_energia_soles", "double", "#,0", True, "Energía valorizada al costo marginal (S/)."),
        ("fecha_mes", "dateTime", "mmm yyyy", True, "Primer día del mes; clave hacia dim_fecha."),
        ("periodo", "string", None, False, "2026 o 2020–2025 (para resaltar en la historia)."),
    ]),
    "dim_barra": ("pbi_dim_barra.csv", "Barras de transferencia del SEIN.", [
        ("barra", "string", None, False, "Barra (nombre COES y tensión)."),
        ("tension_kv", "double", "#,0", False, "Tensión de la barra (kV)."),
        ("meses_con_dato", "int64", "0", True, "Meses con dato."),
        ("corredor", "string", None, False, "Corredor (solo barras clave)."),
        ("es_clave", "boolean", None, True, "Barra clave para la historia."),
    ]),
    "congestion_red": ("pbi_congestion_red.csv", "Horas con congestión según la red de la barra más afectada en cada media hora.", [
        ("fecha_mes", "dateTime", "mmm yyyy", True, "Primer día del mes; clave hacia dim_fecha."),
        ("barra", "string", None, False, "Barra con el componente de congestión más alto."),
        ("red", "string", None, False, "Red troncal (220 kV o más) o redes locales."),
        ("horas", "double", "#,0", True, "Horas con congestión significativa."),
    ]),
    "lineas": ("pbi_lineas_congestionadas.csv", "Horas congestionadas por línea según el registro del COES (IEOD, desde noviembre de 2024).", [
        ("fecha_mes", "dateTime", "mmm yyyy", True, "Primer día del mes; clave hacia dim_fecha."),
        ("linea", "string", None, False, "Línea de transmisión y tensión."),
        ("horas", "double", "#,0", True, "Horas registradas con congestión."),
    ]),
}
# columnas calculadas (nombre, DAX, tipo, descripción)
CALCULADAS = {
    "obras": [("Tecnología", "SWITCH ( 'obras'[tipo], \"Central nueva: Eolica\", \"Eólica\", \"Central nueva: Solar\", \"Solar\", "
               "\"Central nueva: Hidroelectrica\", \"Hidroeléctrica\", \"Central nueva: Termoelectrica\", \"Térmica\" )",
               "string", "Tecnología de la central nueva.")],
}
M_TIPO = {"string": "type text", "int64": "Int64.Type", "double": "type number", "dateTime": "type datetime",
          "boolean": "type logical"}

MEDIDAS = [
    ("Horas con Congestión", "SUM ( 'cmg_mes_sistema'[horas_congestion] )", "#,0", "Horas con congestión significativa en el sistema."),
    ("% Tiempo con Congestión", "DIVIDE ( SUM ( 'cmg_mes_sistema'[intervalos_cong] ), SUM ( 'cmg_mes_sistema'[intervalos] ) )", "0.0%", "Parte del tiempo con congestión significativa."),
    ("Diferencia de Precio Max-Min", "AVERAGE ( 'cmg_mes_sistema'[diferencia_max_min] )", "#,0", "Diferencia promedio entre la barra más cara y la más barata en la misma media hora (S/./MWh)."),
    ("CMg Lima", "AVERAGE ( 'cmg_mes_sistema'[cmg_santa_rosa] )", "#,0", "Costo marginal promedio en Santa Rosa 220 kV (S/./MWh)."),
    ("Intensidad Congestión Barra", "AVERAGE ( 'cmg_mes_barra'[cong_abs_prom] )", "#,0.0", "Congestión promedio en valor absoluto (S/./MWh): cuánto separa la congestión el precio de la barra del resto."),
    ("Horas Congestión Barra", "SUM ( 'cmg_mes_barra'[horas_congestion] )", "#,0", "Horas en que la barra tuvo algún componente de congestión (|valor| > 0,01 S/./MWh)."),
    ("CMg Barra", "AVERAGE ( 'cmg_mes_barra'[cmg_prom] )", "#,0.0", "Costo marginal promedio de la barra (S/./MWh)."),
    ("Congestión Barra", "AVERAGE ( 'cmg_mes_barra'[cong_prom] )", "#,0.0", "Componente de congestión promedio (S/./MWh)."),
    ("Energía Barra", "AVERAGE ( 'cmg_mes_barra'[ener_prom] )", "#,0.0", "Componente de energía promedio (S/./MWh)."),
    ("% Tiempo Congestión Barra", "DIVIDE ( AVERAGE ( 'cmg_mes_barra'[pct_int_cong] ), 100 )", "0.0%", "Parte del tiempo en que la barra tuvo algún componente de congestión (|valor| > 0,01 S/./MWh)."),
    ("Congestión por Hora", "AVERAGE ( 'cmg_hora_barra'[cong_abs_prom] )", "#,0", "Congestión absoluta promedio por hora del día (S/./MWh)."),
    ("Fallas Red Troncal", "CALCULATE ( COUNTROWS ( 'eventos' ), 'eventos'[es_falla] = TRUE (), 'eventos'[red_troncal] = TRUE () )", "#,0", "Desconexiones y recierres en equipos de 220 kV o más."),
    ("Fallas", "CALCULATE ( COUNTROWS ( 'eventos' ), 'eventos'[es_falla] = TRUE () )", "#,0", "Desconexiones y recierres."),
    ("Sobrecosto Congestión (M S/)", "DIVIDE ( SUM ( 'costo_zona'[costo_cong_soles] ), 1000000 )", "#,0.0", "Costo estimado de la congestión para la demanda, en millones de soles."),
    ("Sobrecosto Norte (M S/)", "CALCULATE ( [Sobrecosto Congestión (M S/)], 'costo_zona'[zona] = \"Norte\" )", "#,0.0", "Sobrecosto estimado para la demanda del norte, en millones de soles."),
    ("MW Nuevos", "SUM ( 'obras'[potencia_mw] )", "#,0", "Potencia de centrales nuevas (MW)."),
    ("Obras de Transmisión", "CALCULATE ( COUNTROWS ( 'obras' ), 'obras'[tipo] = \"Transmisión integrada\" )", "#,0", "Obras de transmisión integradas al SEIN."),
    ("Obras de 500 kV", "CALCULATE ( COUNTROWS ( 'obras' ), 'obras'[tipo] = \"Transmisión integrada\", 'obras'[tension_kv] >= 500 )", "#,0", "Obras de transmisión de 500 kV integradas al SEIN."),
    ("Diferencia Mediana", "AVERAGE ( 'cmg_mes_sistema'[diferencia_mediana] )", "#,0", "Mediana mensual de la diferencia entre la barra más cara y la más barata, promediada (S/./MWh)."),
    ("Retraso COYA (meses)", "VAR Previsto = CALCULATE ( MIN ( 'obras'[fecha] ), REMOVEFILTERS ( 'obras' ), REMOVEFILTERS ( 'dim_fecha' ), 'obras'[tipo] = \"Obra planificada\", CONTAINSSTRING ( 'obras'[nombre], \"COYA\" ) ) VAR Real = CALCULATE ( MIN ( 'obras'[fecha] ), REMOVEFILTERS ( 'obras' ), REMOVEFILTERS ( 'dim_fecha' ), 'obras'[tipo] = \"Obra con retraso\", CONTAINSSTRING ( 'obras'[nombre], \"COYA\" ) ) RETURN DATEDIFF ( Previsto, Real, MONTH )", "0", "Meses entre la fecha prevista del enlace COYA 500 kV (contrato + 46 meses) y su operación comercial."),
    ("Plazo COYA (meses)", "VAR Previsto = CALCULATE ( MIN ( 'obras'[fecha] ), REMOVEFILTERS ( 'obras' ), REMOVEFILTERS ( 'dim_fecha' ), 'obras'[tipo] = \"Obra planificada\", CONTAINSSTRING ( 'obras'[nombre], \"COYA\" ) ) RETURN DATEDIFF ( DATE ( 2018, 1, 29 ), Previsto, MONTH )", "0", "Plazo del contrato del enlace COYA 500 kV, firmado el 29 de enero de 2018."),
    ("Horas por Tipo de Red", "SUM ( 'congestion_red'[horas] )", "#,0", "Horas con congestión, según la red de la barra más afectada."),
    ("Horas Línea Congestionada", "SUM ( 'lineas'[horas] )", "#,0", "Horas en que el COES registró la línea congestionada."),
    ("MW Renovables Acumulados", "VAR Hasta = MAX ( 'dim_fecha'[Fecha] ) RETURN CALCULATE ( SUM ( 'obras'[potencia_mw] ), REMOVEFILTERS ( 'dim_fecha' ), 'dim_fecha'[Fecha] >= DATE ( 2023, 1, 1 ), 'dim_fecha'[Fecha] <= Hasta, 'obras'[Tecnología] IN { \"Eólica\", \"Solar\" } )", "#,0", "MW eólicos y solares que entraron desde 2023, acumulados."),
]


def tmdl_tabla(nombre: str, archivo: str, desc: str, cols: list) -> str:
    out = [f"/// {desc}", f"table {nombre}", f"\tlineageTag: {tag('t', nombre)}", ""]
    for c, dt, fmt, oculta, d in cols:
        out += [f"\t/// {d}", f"\tcolumn {c}", f"\t\tdataType: {dt}"]
        if oculta:
            out.append("\t\tisHidden")
        if fmt:
            out.append(f"\t\tformatString: {fmt}")
        out += [f"\t\tlineageTag: {tag('c', nombre, c)}", "\t\tsummarizeBy: none", f"\t\tsourceColumn: {c}", ""]
    for c, expr, dt, d in CALCULADAS.get(nombre, []):
        out += [f"\t/// {d}", f"\tcolumn {c} = {expr}", f"\t\tdataType: {dt}",
                f"\t\tlineageTag: {tag('c', nombre, c)}", "\t\tsummarizeBy: none", ""]
    nombres = ", ".join(f'"{c[0]}"' for c in cols)
    no_texto = ", ".join(f'"{c[0]}"' for c in cols if c[1] != "string")
    tipos = ", ".join(f'{{"{c[0]}", {M_TIPO[c[1]]}}}' for c in cols)
    out += [f"\tpartition {nombre} = m", "\t\tmode: import", "\t\tsource =",
            "\t\t\t\tlet",
            f'\t\t\t\t    Origen = Csv.Document(File.Contents(RutaDatos & "{archivo}"), [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),',
            "\t\t\t\t    Encabezados = Table.PromoteHeaders(Origen, [PromoteAllScalars = true]),",
            f"\t\t\t\t    Columnas = Table.SelectColumns(Encabezados, {{{nombres}}}),",
            f'\t\t\t\t    VaciosANulo = Table.ReplaceValue(Columnas, "", null, Replacer.ReplaceValue, {{{no_texto}}}),',
            f'\t\t\t\t    Tipos = Table.TransformColumnTypes(VaciosANulo, {{{tipos}}}, "en-US")',
            "\t\t\t\tin", "\t\t\t\t    Tipos", ""]
    return "\n".join(out)


def tmdl_fecha() -> str:
    cols = [
        ("Año", "YEAR ( 'dim_fecha'[Fecha] )", "int64", "0", False, None, "Año calendario."),
        ("Mes", "MONTH ( 'dim_fecha'[Fecha] )", "int64", "0", True, None, "Número de mes."),
        ("Mes Corto", "SWITCH ( MONTH ( 'dim_fecha'[Fecha] ), 1, \"Ene\", 2, \"Feb\", 3, \"Mar\", 4, \"Abr\", 5, \"May\", 6, \"Jun\", 7, \"Jul\", 8, \"Ago\", 9, \"Sep\", 10, \"Oct\", 11, \"Nov\", 12, \"Dic\" )", "string", None, False, "Mes", "Mes abreviado."),
        ("Inicio de Mes", "DATE ( YEAR ( 'dim_fecha'[Fecha] ), MONTH ( 'dim_fecha'[Fecha] ), 1 )", "dateTime", "mmm yyyy", False, None, "Primer día del mes."),
        ("Tramo", "IF ( YEAR ( 'dim_fecha'[Fecha] ) = 2026 && MONTH ( 'dim_fecha'[Fecha] ) IN { 5, 6 }, \"Mayo y junio de 2026\", \"Los demás meses\" )", "string", None, False, None, "Separa el pico de mayo–junio de 2026 del resto."),
        ("Temporada", "IF ( MONTH ( 'dim_fecha'[Fecha] ) IN { 12, 1, 2, 3, 4 }, \"Lluvias\", \"Estiaje\" )", "string", None, False, None, "Lluvias (dic-abr) o estiaje (may-nov)."),
    ]
    out = ["/// Calendario diario 2020-2027.", "table dim_fecha", f"\tlineageTag: {tag('t', 'dim_fecha')}",
           "\tdataCategory: Time", "", "\t/// Día calendario.", "\tcolumn Fecha", "\t\tisUnique", "\t\tisKey",
           "\t\tformatString: dd/mm/yyyy", f"\t\tlineageTag: {tag('c', 'dim_fecha', 'Fecha')}",
           "\t\tsummarizeBy: none", "\t\tisNameInferred", "\t\tsourceColumn: [Fecha]", ""]
    for n, expr, dt, fmt, oculta, orden, d in cols:
        q = f"'{n}'" if " " in n else n
        out += [f"\t/// {d}", f"\tcolumn {q} = {expr}", f"\t\tdataType: {dt}"]
        if oculta:
            out.append("\t\tisHidden")
        if fmt:
            out.append(f"\t\tformatString: {fmt}")
        out += [f"\t\tlineageTag: {tag('c', 'dim_fecha', n)}", "\t\tsummarizeBy: none"]
        if orden:
            out.append(f"\t\tsortByColumn: {orden}")
        out.append("")
    out += ["\tpartition dim_fecha = calculated", "\t\tmode: import",
            "\t\tsource = SELECTCOLUMNS ( CALENDAR ( DATE ( 2020, 1, 1 ), DATE ( 2027, 12, 31 ) ), \"Fecha\", [Date] )", ""]
    return "\n".join(out)


def tmdl_metricas() -> str:
    out = ["/// Medidas del reporte.", "table Metricas", f"\tlineageTag: {tag('t', 'Metricas')}", ""]
    for n, expr, fmt, d in MEDIDAS:
        out += [f"\t/// {d}", f"\tmeasure '{n}' = {expr}", f"\t\tformatString: {fmt}",
                f"\t\tlineageTag: {tag('m', n)}", ""]
    out += ["\tpartition Metricas = m", "\t\tmode: import", "\t\tsource =", "\t\t\t\tlet",
            "\t\t\t\t    Tabla = #table(type table [Columna = text], {})", "\t\t\t\tin", "\t\t\t\t    Tabla", ""]
    return "\n".join(out)


RELACIONES = [("cmg_mes_sistema", "fecha_mes", "dim_fecha", "Fecha"),
              ("cmg_mes_barra", "fecha_mes", "dim_fecha", "Fecha"),
              ("cmg_hora_barra", "fecha_mes", "dim_fecha", "Fecha"),
              ("eventos", "fecha", "dim_fecha", "Fecha"),
              ("obras", "fecha_mes", "dim_fecha", "Fecha"),
              ("costo_zona", "fecha_mes", "dim_fecha", "Fecha"),
              ("congestion_red", "fecha_mes", "dim_fecha", "Fecha"),
              ("lineas", "fecha_mes", "dim_fecha", "Fecha"),
              ("cmg_mes_barra", "barra", "dim_barra", "barra"),
              ("cmg_hora_barra", "barra", "dim_barra", "barra")]


def escribir(ruta: Path, texto: str) -> None:
    ruta.parent.mkdir(parents=True, exist_ok=True)
    ruta.write_text(texto, encoding="utf-8")


def modelo(ruta_datos: str) -> None:
    if SM.exists():
        shutil.rmtree(SM)
    d = SM / "definition"
    L.escribir_json(SM / "definition.pbism", {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/semanticModel/definitionProperties/1.0.0/schema.json",
        "version": "4.2", "settings": {"qnaEnabled": False}})
    plataforma(SM, "SemanticModel")
    escribir(d / "database.tmdl", "database\n\tcompatibilityLevel: 1606\n\n")
    refs = "\n".join(f"ref table {t}" for t in [*TABLAS, "dim_fecha", "Metricas"])
    escribir(d / "model.tmdl", "model Model\n\tculture: es-PE\n\tdefaultPowerBIDataSourceVersion: powerBI_V3\n"
             "\tdiscourageImplicitMeasures\n\tsourceQueryCulture: es-PE\n\n" + refs + "\n\n")
    escribir(d / "expressions.tmdl",
             "/// Carpeta que contiene los CSV pbi_*.csv, terminada en \\. Si mueves el proyecto, edita este parámetro "
             "(Transformar datos > Editar parámetros) o ejecuta python scripts/build_pbip.py --ruta <carpeta>.\n"
             f'expression RutaDatos = "{ruta_datos}" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]\n'
             f"\tlineageTag: {tag('e', 'RutaDatos')}\n\n")
    for n, (archivo, desc, cols) in TABLAS.items():
        escribir(d / "tables" / f"{n}.tmdl", tmdl_tabla(n, archivo, desc, cols))
    escribir(d / "tables" / "dim_fecha.tmdl", tmdl_fecha())
    escribir(d / "tables" / "Metricas.tmdl", tmdl_metricas())
    rel = []
    for a, ca, b, cb in RELACIONES:
        rel += [f"relationship {a}_{ca}_{b}", f"\tfromColumn: {a}.{ca}", f"\ttoColumn: {b}.{cb}", ""]
    escribir(d / "relationships.tmdl", "\n".join(rel) + "\n")


# ============================================================== REPORTE (PBIR)
# Identidad visual (brownfield, mismo tono que el dashboard de eventos): "sobrio técnico" sobre lienzo gris claro,
# tarjetas blancas con radio 8. Firma: el rojo marca el problema (norte, 2026, sobrecosto) y aparece como barra
# de acento en las tarjetas KPI. Las identidades (zona, corredor, tipo de central) usan tonos de la paleta
# categórica validada con el skill dataviz; el gris queda solo para "contexto".
ANIO = F("dim_fecha", "Año")
INICIO_MES = F("dim_fecha", "Inicio de Mes", nombre="Mes")
CORREDOR = F("dim_barra", "corredor", nombre="Corredor")
BARRA = F("dim_barra", "barra", nombre="Barra")
HORA = F("cmg_hora_barra", "hora", nombre="Hora del día")
TIPO_OBRA = F("obras", "tipo", nombre="Tipo")
TECNOLOGIA = F("obras", "Tecnología")
TRAMO = F("dim_fecha", "Tramo", nombre="Meses")
MES_CORTO = F("dim_fecha", "Mes Corto", nombre="Mes")
RED = F("congestion_red", "red", nombre="Red")
LINEA = F("lineas", "linea", nombre="Línea")
NOMBRE_OBRA = F("obras", "nombre", nombre="Obra o hito")
FECHA_OBRA = F("obras", "fecha", nombre="Fecha")
PERIODO = F("cmg_mes_sistema", "periodo", nombre="Periodo")
ES_CLAVE = F("dim_barra", "es_clave")
ZONA = F("costo_zona", "zona", nombre="Zona")
PERIODO_COSTO = F("costo_zona", "periodo", nombre="Periodo")
FECHA_MES_COSTO = F("costo_zona", "fecha_mes", nombre="Mes")
COLOR_TEC = {"Eólica": "#00B894", "Solar": "#F2A600", "Hidroeléctrica": "#257DE0", "Térmica": "#EE7FAC"}
HORAS_BARRA_AGG = F("cmg_mes_barra", "cong_abs_prom", "agg", funcion=1)
ANIOS = list(range(2020, 2027))
RENOVABLES = ["Eólica", "Solar"]
m = L.m


def con_filtros(vis: dict, *filtros: dict) -> dict:
    vis = dict(vis)
    previos = vis.get("filterConfig", {}).get("filters", [])
    vis["filterConfig"] = {"filters": previos + list(filtros)}
    return vis


def kpi(medida: F, etiqueta: str, detalle: str, acento: str, *filtros: dict) -> dict:
    t = L.tarjeta(medida, etiqueta, detalle, acento, f"KPI: {etiqueta}. {detalle}")
    return con_filtros(t, *filtros) if filtros else t


def slicer_anio() -> dict:
    estados = {"default": ("#FFFFFF", GRIS, 1), "hover": ("#F1F3F5", "#8A99A8", 1), "selected": ("#DDE2E7", FOCO, 2)}
    objetos = {
        "layout": [props(columnCount=lit(7), rowCount=lit(1))],
        "value": [props(show=lit(True), fontSize=lit(11), fontColor=color(L.TXT1), horizontalAlignment=lit("center"))],
        "label": [{"properties": {"show": lit(False)}, "selector": {"id": "default"}}],
        "selection": [props(singleSelect=lit(False), selectAllCheckboxEnabled=lit(False))],
        "shapeCustomRectangle": [props(tileShape=lit("rectangleRounded"), rectangleRoundedCurve=lit(14))],
        "fillCustom": [{"properties": {"show": lit(True), "fillColor": color(f), "transparency": lit(0)},
                        "selector": {"id": e}} for e, (f, _, _) in estados.items()],
        "outline": [{"properties": {"show": lit(True), "lineColor": color(o), "weight": lit(w)},
                     "selector": {"id": e}} for e, (_, o, w) in estados.items()],
    }
    vco = L.contenedor("Año", None, "Selector de año en botones, 2020 a 2026; sin selección se ven todos.",
                       borde=False, padding=4, fondo=None, tam_titulo=10)
    return {"visualType": "advancedSlicerVisual",
            "syncGroup": {"groupName": "sg_anio", "fieldChanges": True, "filterChanges": True},
            "query": {"queryState": {"Values": {"projections": [ANIO.proy()]}}},
            "objects": objetos, "visualContainerObjects": vco,
            "filterConfig": {"filters": [L.filtro_valores(ANIO, ANIOS)]}}


def texto_rico(parrafos: list[list[tuple[str, str]]], alt: str) -> dict:
    """Textbox con varios estilos dentro de un mismo párrafo. Estilos: k (antetítulo), t (título), tb (título
    resaltado), tr (título en rojo), s (subtítulo), p, pb (párrafo resaltado), n (nota), cifra."""
    est = {"k": ("Segoe UI Semibold", "10pt", ROJO_TXT), "t": ("Segoe UI Semibold", "20pt", L.TXT2),
           "tb": ("Segoe UI Bold", "20pt", L.TXT1), "tr": ("Segoe UI Bold", "20pt", ROJO_TXT),
           "s": ("Segoe UI", "11pt", L.TXT2), "p": ("Segoe UI", "12pt", L.TXT2),
           "pb": ("Segoe UI Semibold", "12pt", L.TXT1), "cifra": ("Segoe UI Bold", "26pt", ROJO_TXT),
           "n": ("Segoe UI", "9pt", L.TXT2)}
    ps = []
    for runs in parrafos:
        ps.append({"textRuns": [{"value": txt, "textStyle": {"fontFamily": est[e][0], "fontSize": est[e][1],
                                                             "color": est[e][2]}} for e, txt in runs],
                   "horizontalTextAlignment": "left"})
    return {"visualType": "textbox", "objects": {"general": [{"properties": {"paragraphs": ps}}]},
            "visualContainerObjects": L.contenedor(None, None, alt, borde=False, padding=0, fondo=None)}


def grafico_medidas(tipo: str, categoria: F, medidas: list[tuple[F, str]], **kw) -> dict:
    """Gráfico con varias medidas como series (p. ej. promedio frente a mediana), cada una con su color."""
    v = L.grafico(tipo, categoria, medidas[0][0], **kw)
    v["query"]["queryState"]["Y"] = {"projections": [f.proy() for f, _ in medidas]}
    v["objects"]["dataPoint"] = [{"properties": {"fill": color(c)}, "selector": {"metadata": f.ref}}
                                 for f, c in medidas]
    v["objects"]["legend"] = [props(show=lit(True), position=lit("Top"), fontSize=lit(10),
                                    labelColor=color(L.TXT2), showTitle=lit(False))]
    return v


def tabla_simple(campos: list[F], *, titulo: str, subtitulo: str, alt: str, orden: dict, filtros: list[dict]) -> dict:
    objetos = L.formato_tabla()
    objetos["total"] = [props(totals=lit(False))]
    objetos["values"][0]["properties"]["wordWrap"] = lit(True)
    return {"visualType": "tableEx",
            "query": {"queryState": {"Values": {"projections": [f.proy() for f in campos]}}, "sortDefinition": orden},
            "objects": objetos, "visualContainerObjects": L.contenedor(titulo, subtitulo, alt),
            "filterConfig": {"filters": filtros}}


# ---------------------------------------------------------------- 1. Exploración
def pagina_exploracion(cifras: dict) -> tuple[str, str, list]:
    v = [("titulo", (32, 24, 1000, 96), L.texto([
            ("titulo", "¿Dónde y cuándo se congestiona la red de transmisión?"),
            ("subtitulo", "Costos marginales del COES cada 30 minutos, enero de 2020 a noviembre de 2026")],
            "Título de la página")),
         ("anio", (1056, 24, 560, 96), slicer_anio()),
         ("corredor", (1640, 24, 248, 96), L.slicer(CORREDOR, "Corredor", "Dropdown", grupo="sg_corredor"))]
    kpis = [
        (m("Horas con Congestión"), "Horas con congestión", "Alguna barra con 1 S/./MWh o más", ROJO),
        (m("Diferencia de Precio Max-Min"), "Brecha de precios (S/./MWh)", "Barra más cara menos la más barata", FOCO),
        (m("CMg Lima"), "Costo marginal en Lima (S/./MWh)", "Promedio en Santa Rosa 220 kV", FOCO),
        (m("Fallas Red Troncal"), "Fallas en la red troncal", "Equipos de 220 kV o más", FOCO),
        (m("Sobrecosto Norte (M S/)"), "Pagado de más por el norte (M S/)", "Estimado con Trujillo 220 kV", ROJO),
    ]
    for i, (med, et, det, ac) in enumerate(kpis):
        v.append((f"kpi{i}", (32 + i * 376, 136, 352, 136), L.tarjeta(med, et, det, ac, f"KPI: {et}. {det}")))
    v += [
        ("tendencia", (32, 296, 1088, 360), L.grafico(
            "columnChart", INICIO_MES, m("Horas con Congestión"), serie=PERIODO,
            colores_serie={"2020–2024": CONTEXTO, "2025–2026": ROJO}, con_etiquetas=False,
            eje_valor=True, orden=L.orden_por(INICIO_MES, desc=False),
            tooltips=[m("Diferencia de Precio Max-Min"), m("CMg Lima")],
            titulo="¿Está creciendo la congestión?",
            subtitulo="Horas con congestión por mes",
            alt="Columnas de horas con congestión por mes de 2020 a 2026; 2025 y 2026 en rojo.")),
        ("barras", (1144, 296, 744, 360), L.grafico(
            "barChart", BARRA, m("Intensidad Congestión Barra", "Congestión (S/./MWh)"), serie=CORREDOR,
            colores_serie=CORREDOR_COLOR, orden=L.orden_por(m("Intensidad Congestión Barra")),
            filtros=[L.filtro_topn(BARRA, HORAS_BARRA_AGG, 10), L.filtro_valores(ES_CLAVE, [True])],
            titulo="¿Qué barras clave se congestionan más?",
            subtitulo="Congestión promedio (S/./MWh, valor absoluto)",
            alt="Barras horizontales de intensidad de congestión por barra clave, coloreadas por corredor.")),
        ("obras", (32, 680, 744, 368), L.grafico(
            "columnChart", ANIO, m("MW Nuevos"), serie=TECNOLOGIA, colores_serie=COLOR_TEC, con_etiquetas=False,
            eje_valor=True, orden=L.orden_por(ANIO, desc=False), eje_categorico=True,
            filtros=[L.filtro_valores(ANIO, ANIOS)],
            titulo="¿Cuánta generación nueva entró a la red?",
            subtitulo="MW en operación comercial, por año y tipo",
            alt="Columnas apiladas de MW nuevos por año y tipo de central.")),
        ("calor", (800, 680, 1088, 368), L.matriz(
            BARRA, HORA, m("Congestión por Hora"), relleno=2,
            filtros=[L.filtro_topn(BARRA, HORAS_BARRA_AGG, 10), L.filtro_valores(ES_CLAVE, [True])],
            titulo="¿A qué hora del día aparece?",
            subtitulo="Congestión promedio (S/./MWh). Más oscuro = más congestión.",
            alt="Matriz de calor de congestión por barra clave y hora del día.")),
    ]
    return "exploracion", "1. Exploración", v


# ---------------------------------------------------------------- 2. Detalle por barra
def slicer_barra(inicial: str) -> dict:
    s = L.slicer(BARRA, "Barra", "Basic", busqueda=True)
    f = L.filtro_valores(BARRA, [inicial])
    s["objects"].setdefault("general", [props()])
    s["objects"]["general"][0]["properties"]["filter"] = {"filter": f["filter"]}
    return s


def pagina_detalle() -> tuple[str, str, list]:
    cols = [F("dim_fecha", "Inicio de Mes", nombre="Mes"), m("CMg Barra", "Costo marginal"),
            m("Energía Barra", "Componente energía"), m("Congestión Barra", "Componente congestión"),
            m("% Tiempo Congestión Barra", "% del tiempo con algo de congestión"), m("Horas Congestión Barra", "Horas con algo de congestión")]
    v = [("titulo", (32, 24, 1296, 96), L.texto([
            ("titulo", "Detalle por barra: ¿cuánto del precio se debe a la congestión?"),
            ("subtitulo", "Elige una barra (empieza en Trujillo 220, la referencia del norte). Componente negativo = "
                          "energía atrapada (precio más bajo); positivo = la zona paga más.")],
            "Título de la página de detalle")),
         ("anio", (1352, 24, 536, 96), slicer_anio()),
         ("barra", (32, 136, 336, 912), slicer_barra("TRUJILLO 220"))]
    kpis = [(m("CMg Barra"), "Costo marginal (S/./MWh)", "Promedio de los meses del filtro", FOCO),
            (m("Congestión Barra"), "Componente de congestión (S/./MWh)", "Negativo = energía atrapada; positivo = paga más", ROJO),
            (m("% Tiempo Congestión Barra"), "Tiempo con algo de congestión", "Medias horas con componente distinto de cero", FOCO),
            (m("Horas Congestión Barra"), "Horas con algo de congestión", "Cuenta cualquier componente distinto de cero", FOCO)]
    for i, (med, et, det, ac) in enumerate(kpis):
        v.append((f"kpi{i}", (392 + i * 376, 136, 360, 136), L.tarjeta(med, et, det, ac, f"KPI: {et}. {det}")))
    v += [("linea", (392, 296, 1496, 352), L.grafico(
              "lineChart", INICIO_MES, m("Congestión Barra", "Componente congestión"), color_unico=ROJO,
              con_etiquetas=False, eje_valor=True, orden=L.orden_por(INICIO_MES, desc=False),
              tooltips=[m("CMg Barra"), m("Horas Congestión Barra")],
              titulo="¿Cómo cambia la congestión de la barra mes a mes? (S/./MWh)",
              subtitulo="Sobre cero: la zona paga más que el resto. Con varias barras elegidas se promedian.",
              alt="Línea del componente de congestión por mes de la barra elegida.")),
          ("tabla", (392, 672, 1496, 376), L.tabla(
              cols, color_por=m("Horas Congestión Barra"), orden=L.orden_por(F("dim_fecha", "Inicio de Mes"), desc=True),
              titulo="Mes a mes", subtitulo="S/./MWh salvo horas y porcentaje. Más oscuro = más horas. Aquí cuenta cualquier componente de congestión distinto de cero.",
              alt="Tabla mensual de la barra elegida."))]
    return "detalle", "2. Detalle por barra", v


# ---------------------------------------------------------------- páginas de hallazgos (una por grupo)
# Plantilla común: antetítulo + mensaje como título, 3 KPIs con barra de acento, gráfico principal y de apoyo a la
# izquierda, y a la derecha dos gráficos que muestran el porqué (el guion de quien presenta vive en la guía .md).
GRAF1, GRAF2 = (32, 296, 1136, 424), (32, 744, 1136, 304)
LADO1, LADO2 = (1192, 296, 696, 424), (1192, 744, 696, 304)


def hallazgo(n: int, clave: str, pestana: str, titulo: str, subtitulo: str, kpis: list, g1: dict, g2: dict,
             lado: list[dict], kicker: str | None = None) -> tuple[str, str, list]:
    k = kicker or f"HALLAZGO {n} DE 5"
    v = [("titulo", (32, 24, 1856, 96), texto_rico(
            [[("k", k)], [("tb", titulo)], [("s", subtitulo)]], f"{k}: {titulo}"))]
    for i, card in enumerate(kpis):
        v.append((f"kpi{i}", (32 + i * 627, 136, 602, 136), card))
    v += [("g1", GRAF1, g1), ("g2", GRAF2, g2)]
    pos = [LADO1, LADO2] if len(lado) == 2 else [(1192, 296 + i * 256, 696, 240) for i in range(3)]
    v += [(f"lado{i}", p, g) for i, (p, g) in enumerate(zip(pos, lado))]
    return clave, pestana, v


def dispersion(detalle: F, x: F, y: F, serie: F, colores: dict, *, titulo: str, subtitulo: str, alt: str,
               filtros: list[dict]) -> dict:
    eje = dict(show=lit(True), fontSize=lit(10), labelColor=color(L.TXT2), showAxisTitle=lit(True),
               titleFontSize=lit(10), titleColor=color(L.TXT2), gridlineShow=lit(True),
               gridlineColor=color(L.BORDE), gridlineStyle=lit("solid"))
    return {"visualType": "scatterChart",
            "query": {"queryState": {"Category": {"projections": [detalle.proy()]}, "Series": {"projections": [serie.proy()]},
                                     "X": {"projections": [x.proy()]}, "Y": {"projections": [y.proy()]}}},
            "objects": {"categoryAxis": [props(**eje)], "valueAxis": [props(**eje)],
                        "dataPoint": L.colores_por_valor(serie, colores),
                        "bubbles": [props(bubbleSize=lit(-5))],
                        "legend": [props(show=lit(True), position=lit("Top"), fontSize=lit(10),
                                         labelColor=color(L.TXT2), showTitle=lit(False))]},
            "visualContainerObjects": L.contenedor(titulo, subtitulo, alt),
            "filterConfig": {"filters": filtros}}


def anio_es(*anios: int) -> dict:
    return L.filtro_valores(ANIO, list(anios))


def pagina_fallas() -> tuple[str, str, list]:
    fallas = m("Fallas Red Troncal", "Fallas en la red troncal")
    horas = m("Horas con Congestión", "Horas con congestión")
    mes = F("dim_fecha", "Mes")
    g1 = L.grafico("columnChart", INICIO_MES, horas, serie=PERIODO,
                   colores_serie={"2020–2024": CONTEXTO, "2025–2026": ROJO}, con_etiquetas=False, eje_valor=True,
                   orden=L.orden_por(INICIO_MES, desc=False), filtros=[L.filtro_valores(ANIO, ANIOS)],
                   titulo="Horas con congestión por mes",
                   subtitulo="Enero de 2020 a noviembre de 2026",
                   alt="Columnas de horas con congestión por mes, 2020 a 2026; pico en mayo y junio de 2026.")
    g2 = L.grafico("columnChart", INICIO_MES, fallas, color_unico=FOCO, con_etiquetas=False, eje_valor=True,
                   orden=L.orden_por(INICIO_MES, desc=False),  # sin diciembre de 2026: aún no tiene precios finales
                   filtros=[L.filtro_valores(ANIO, ANIOS), L.filtro_medida_min(m("CMg Lima"), 1)],
                   titulo="Fallas en la red troncal por mes (desconexiones y recierres, 220 kV o más)",
                   subtitulo="Mismos meses que arriba",
                   alt="Columnas de fallas en la red troncal por mes, 2020 a 2026; en mayo y junio de 2026 son bajas.")
    kpis = [kpi(fallas, "Fallas en la red troncal, may–jun 2026", "Los dos meses del pico de sobrecosto", ROJO,
                anio_es(2026), L.filtro_valores(mes, [5, 6])),
            kpi(horas, "Horas con congestión, may–jun 2026", "Más de un tercio de todo 2026", FOCO,
                anio_es(2026), L.filtro_valores(mes, [5, 6])),
            kpi(fallas, "Fallas en la red troncal, ene–feb 2026", "Más del triple que en mayo–junio", FOCO,
                anio_es(2026), L.filtro_valores(mes, [1, 2]))]
    lado = [
        dispersion(INICIO_MES, fallas, horas, TRAMO, {"Los demás meses": CONTEXTO, "Mayo y junio de 2026": ROJO},
                   titulo="Más fallas no es más congestión",
                   subtitulo="Cada punto es un mes, 2020–2026. Correlación: 0,02.",
                   alt="Dispersión de fallas y horas con congestión por mes; los puntos no siguen ninguna tendencia.",
                   filtros=[L.filtro_valores(ANIO, ANIOS)]),
        L.grafico("columnChart", MES_CORTO, fallas, color_unico=CONTEXTO, colores_categoria={"May": ROJO, "Jun": ROJO},
                  orden=L.orden_por(MES_CORTO, desc=False), filtros=[anio_es(2026), L.filtro_valores(mes, list(range(1, 12)))],
                  titulo="Fallas por mes en 2026", subtitulo="En rojo, los dos meses del pico de sobrecosto.",
                  alt="Columnas de fallas en la red troncal por mes de 2026; mayo 15 y junio 12.")]
    return hallazgo(0, "fallas", "3. Fallas y congestión",
                    "Las fallas no explican el pico de 2026: en mayo y junio hubo pocas fallas en la red troncal",
                    "Horas con congestión y fallas en equipos de 220 kV o más, por mes, 2020–2026.",
                    kpis, g1, g2, lado, kicker="EXPLORACIÓN · PREGUNTA 4")


def pagina_h1() -> tuple[str, str, list]:
    horas = m("Horas con Congestión", "Horas con congestión")
    g1 = L.grafico("columnChart", ANIO, horas, color_unico=CONTEXTO,
                   colores_categoria={a: ROJO for a in (2024, 2025, 2026)}, eje_categorico=True,
                   orden=L.orden_por(ANIO, desc=False), filtros=[L.filtro_valores(ANIO, ANIOS)],
                   titulo="¿Cuántas horas al año hubo congestión?",
                   subtitulo="Horas con congestión en algún punto de la red",
                   alt="Columnas de horas con congestión por año, 2020 a 2026, con forma de U; 2024 a 2026 en rojo.")
    g2 = L.grafico("lineChart", ANIO, m("Intensidad Congestión Barra", "Intensidad (S/./MWh)"), serie=CORREDOR,
                   colores_serie={k: v for k, v in CORREDOR_COLOR.items() if k != "Otras barras"},
                   con_etiquetas=False, eje_valor=True, eje_categorico=True, orden=L.orden_por(ANIO, desc=False),
                   filtros=[L.filtro_valores(ANIO, ANIOS), L.filtro_valores(CORREDOR, ["Otras barras"], excluir=True)],
                   titulo="¿Dónde está la congestión ahora?",
                   subtitulo="Intensidad promedio por corredor (S/./MWh, valor absoluto)",
                   alt="Líneas de intensidad de congestión por corredor troncal y año; el norte sube a 29 en 2026.")
    kpis = [kpi(horas, "Horas con congestión, 2020", "Sobre todo en zonas aisladas o regionales", FOCO, anio_es(2020)),
            kpi(horas, "Horas con congestión, 2023", "Con 2022 (324 horas), el piso del periodo", FOCO, anio_es(2023)),
            kpi(horas, "Horas con congestión, 2026", "Enero a noviembre: casi el triple que en 2023", ROJO, anio_es(2026))]
    g_red = L.grafico("columnChart", ANIO, m("Horas por Tipo de Red", "Horas"), serie=RED,
                      colores_serie={"Redes locales": CONTEXTO, "Red troncal (220 kV o más)": ROJO}, eje_categorico=True,
                      orden=L.orden_por(ANIO, desc=False), filtros=[L.filtro_valores(ANIO, ANIOS)],
                      titulo="Antes, redes locales; ahora, la red troncal",
                      subtitulo="Horas con congestión según dónde estaba la barra más afectada.",
                      alt="Columnas apiladas por año: en 2020, 271 horas en red troncal; en 2026, 620.")
    g_bar = L.grafico("barChart", F("congestion_red", "barra", nombre="Barra"), m("Horas por Tipo de Red", "Horas"), serie=RED,
                      colores_serie={"Redes locales": CONTEXTO, "Red troncal (220 kV o más)": ROJO},
                      orden=L.orden_por(m("Horas por Tipo de Red")),
                      filtros=[anio_es(2025, 2026), L.filtro_topn(F("congestion_red", "barra"),
                                                                  F("congestion_red", "horas", "agg", funcion=0), 7)],
                      titulo="Las barras más afectadas en 2025–2026", subtitulo="Horas en que fue la más afectada del país.",
                      alt="Barras horizontales con las barras más afectadas en 2025 y 2026.")
    g_bar["objects"]["legend"] = [props(show=lit(False))]
    lado = [g_red, g_bar]
    return hallazgo(1, "h1", "H1 · La U de la congestión",
                    "La congestión dibuja una U: bajó en 2022–2023 y desde 2024 vuelve, ahora en la red troncal",
                    "Horas del año en que alguna barra del país tuvo congestión significativa (≥ 1 S/./MWh). 2026 cubre enero a noviembre.",
                    kpis, g1, g2, lado)


def pagina_h2(c: dict) -> tuple[str, str, list]:
    costo = m("Sobrecosto Congestión (M S/)", "Sobrecosto (M S/)")
    g1 = L.grafico("clusteredColumnChart", ANIO, costo, serie=ZONA, colores_serie=ZONA_COLOR, eje_valor=True,
                   eje_categorico=True, con_etiquetas=False, orden=L.orden_por(ANIO, desc=False),
                   filtros=[L.filtro_valores(ANIO, ANIOS)],
                   titulo="¿Quién paga la congestión?",
                   subtitulo="Sobrecosto estimado por año y zona (millones de soles). Bajo cero = la zona pagó menos.",
                   alt="Columnas agrupadas de sobrecosto por año para norte, centro y sur; el norte llega a 298 millones en 2026.")
    g2 = L.grafico("columnChart", FECHA_MES_COSTO, costo, serie=PERIODO_COSTO,
                   colores_serie={"2020–2025": CONTEXTO, "2026": ROJO}, con_etiquetas=False, eje_valor=True,
                   orden=L.orden_por(FECHA_MES_COSTO, desc=False),
                   filtros=[L.filtro_valores(ZONA, ["Norte"]), anio_es(2025, 2026)],
                   titulo="¿Cuándo se disparó en el norte?",
                   subtitulo=f"Millones de soles por mes. Mayo y junio de 2026 suman S/ {c['norte_mayjun']:.0f} M.",
                   alt="Columnas mensuales del sobrecosto del norte en 2025 y 2026, con picos en mayo y junio de 2026.")
    g2["objects"]["legend"] = [props(show=lit(False))]
    kpis = [kpi(costo, "Norte, 2026 (millones S/)", "8,5 veces lo de 2025", ROJO,
                L.filtro_valores(ZONA, ["Norte"]), anio_es(2026)),
            kpi(costo, "Norte, 2025 (millones S/)", "El año anterior, como referencia", FOCO,
                L.filtro_valores(ZONA, ["Norte"]), anio_es(2025)),
            kpi(costo, "Centro, 2026 (millones S/)", "Negativo: energía barata que no pudo salir al norte", FOCO,
                L.filtro_valores(ZONA, ["Centro"]), anio_es(2026))]
    reps = ["TRUJILLO 220", "SANTA ROSA 220", "SOCABAYA 220"]
    g_par = L.grafico("lineChart", INICIO_MES, m("Congestión Barra", "Congestión (S/./MWh)"), serie=BARRA,
                      colores_serie=dict(zip(reps, (ZONA_COLOR["Norte"], ZONA_COLOR["Centro"], ZONA_COLOR["Sur"]))),
                      con_etiquetas=False, eje_valor=True, orden=L.orden_por(INICIO_MES, desc=False),
                      filtros=[L.filtro_valores(BARRA, reps), anio_es(2025, 2026)],
                      titulo="La misma línea llena, vista desde los dos lados",
                      subtitulo="Componente de congestión (S/./MWh): norte (Trujillo), centro (Santa Rosa) y sur (Socabaya).",
                      alt="Líneas mensuales 2025–2026: en mayo de 2026 Trujillo sube a 164 y Santa Rosa y Socabaya bajan a -29.")
    g_lin = L.grafico("barChart", LINEA, m("Horas Línea Congestionada", "Horas"), color_unico=CONTEXTO,
                      colores_categoria={"Carabayllo–Chimbote 500 kV": ROJO},
                      orden=L.orden_por(m("Horas Línea Congestionada")),
                      filtros=[anio_es(2026), L.filtro_topn(LINEA, F("lineas", "horas", "agg", funcion=0), 6)],
                      titulo="La línea que más se llenó en 2026", subtitulo="Horas con congestión registradas por el COES.",
                      alt="Barras horizontales: Carabayllo–Chimbote 500 kV, 446 horas, la línea más congestionada de 2026.")
    lado = [g_par, g_lin]
    return hallazgo(2, "h2", "H2 · El costo del norte",
                    f"En 2026 la congestión le costó a la demanda del norte unos S/ {c['norte_2026']:.0f} millones",
                    "Sobrecosto estimado por zona: componente de congestión en una barra representativa × energía consumida. "
                    "Negativo = la zona pagó menos.", kpis, g1, g2, lado)


def pagina_h3(c: dict) -> tuple[str, str, list]:
    prom = m("Diferencia de Precio Max-Min", "Brecha promedio")
    med = m("Diferencia Mediana", "Brecha mediana")
    g1 = grafico_medidas("clusteredColumnChart", ANIO, [(prom, ROJO), (med, CONTEXTO)], eje_categorico=True,
                         eje_valor=True, con_etiquetas=True, orden=L.orden_por(ANIO, desc=False),
                         filtros=[L.filtro_valores(ANIO, ANIOS)],
                         titulo="¿El precio se separa todo el tiempo o solo a ratos?",
                         subtitulo="Brecha entre la barra más cara y la más barata (S/./MWh)",
                         alt="Columnas agrupadas por año de la brecha promedio y la brecha mediana; en 2026 el promedio es 141 y la mediana 46.")
    g2 = L.grafico("columnChart", INICIO_MES, prom, serie=PERIODO,
                   colores_serie={"2020–2024": CONTEXTO, "2025–2026": ROJO}, con_etiquetas=False, eje_valor=True,
                   orden=L.orden_por(INICIO_MES, desc=False), filtros=[L.filtro_valores(ANIO, ANIOS)],
                   titulo="¿Cuándo ocurren esos episodios?",
                   subtitulo="Brecha promedio por mes (S/./MWh)",
                   alt="Columnas mensuales de la brecha promedio de precios, 2020 a 2026.")
    g2["objects"]["legend"] = [props(show=lit(False))]
    kpis = [kpi(prom, "Brecha promedio 2026 (S/./MWh)", f"{c['veces']:.1f}".replace(".", ",") + " veces el promedio de 2021–2024",
                ROJO, anio_es(2026)),
            kpi(med, "Brecha mediana 2026 (S/./MWh)", "No es récord: en 2023 fue 73", FOCO, anio_es(2026)),
            kpi(prom, "Brecha promedio 2021–2024", "La referencia de años «normales»", FOCO, anio_es(2021, 2022, 2023, 2024))]
    g_cal = L.matriz(ANIO, MES_CORTO, m("Diferencia de Precio Max-Min", "Brecha"), relleno=8,
                     titulo="Los episodios, mes por mes", subtitulo="Brecha promedio (S/./MWh). Más oscuro = más brecha.",
                     alt="Mapa de calor de la brecha por año y mes; destacan diciembre de 2022 y marzo y mayo de 2026.",
                     filtros=[L.filtro_valores(ANIO, ANIOS)])
    casos = ["CORACORA 60", "LLIPATA 60", "SANTA ROSA 220"]
    g_naz = L.grafico("barChart", BARRA, m("CMg Barra", "Costo marginal"), color_unico=CONTEXTO,
                      colores_categoria={"CORACORA 60": ROJO, "LLIPATA 60": ROJO}, orden=L.orden_por(m("CMg Barra")),
                      filtros=[L.filtro_valores(BARRA, casos), anio_es(2022)],
                      titulo="Un caso extremo: Nazca, 2022",
                      subtitulo="Costo marginal promedio (S/./MWh) en dos barras de 60 kV, frente a Lima (Santa Rosa).",
                      alt="Barras: Coracora y Llipata superan 1 000 S/./MWh en 2022; Santa Rosa, 144.")
    lado = [g_cal, g_naz]
    return hallazgo(3, "h3", "H3 · La brecha de precios",
                    "La brecha de precios entre zonas se dispara por episodios extremos, no por un alza pareja",
                    "Diferencia, en el mismo instante, entre la barra más cara y la más barata del país (S/./MWh): promedio frente a mediana.",
                    kpis, g1, g2, lado)


def pagina_h4() -> tuple[str, str, list]:
    g1 = L.grafico("columnChart", ANIO, m("MW Nuevos", "MW nuevos"), serie=TECNOLOGIA, colores_serie=COLOR_TEC,
                   con_etiquetas=False, eje_valor=True, eje_categorico=True, orden=L.orden_por(ANIO, desc=False),
                   filtros=[L.filtro_valores(ANIO, ANIOS)],
                   titulo="¿Cuánta generación nueva entró a la red?",
                   subtitulo="MW en operación comercial, por año y tipo",
                   alt="Columnas apiladas de MW nuevos por año y tipo de central; crecen la eólica en 2023–2024 y la solar en 2024–2026.")
    g2 = tabla_simple([FECHA_OBRA, TIPO_OBRA, NOMBRE_OBRA], titulo="¿Llegaron a tiempo las obras clave?",
                      subtitulo="Fechas previstas (contratos y Plan de Transmisión) frente a lo que pasó.",
                      alt="Tabla de hitos de obras de transmisión clave: fechas previstas y retrasos.",
                      orden=L.orden_por(FECHA_OBRA, desc=False),
                      filtros=[L.filtro_valores(TIPO_OBRA, ["Obra planificada", "Obra con retraso"])])
    kpis = [kpi(m("MW Nuevos"), "MW eólicos y solares nuevos, 2023–2026", "Energía que hay que llevar a Lima y al norte",
                FOCO, L.filtro_valores(TECNOLOGIA, RENOVABLES), anio_es(2023, 2024, 2025, 2026)),
            kpi(m("Obras de 500 kV"), "Obras de 500 kV integradas, 2023–2026", "Las líneas grandes que mueven energía entre zonas",
                FOCO, anio_es(2023, 2024, 2025, 2026)),
            kpi(m("Retraso COYA (meses)"), "Meses de retraso del enlace COYA 500 kV", "Previsto para nov-2021; operó en jul-2023", ROJO)]
    g_acu = L.grafico("columnChart", ANIO, m("MW Renovables Acumulados", "MW acumulados"), color_unico=FOCO,
                      eje_categorico=True, orden=L.orden_por(ANIO, desc=False), filtros=[anio_es(2023, 2024, 2025, 2026)],
                      titulo="Eólica y solar nuevas, acumuladas",
                      subtitulo="MW que entraron desde 2023.",
                      alt="Columnas: 296 MW en 2023, 934 en 2024, 1 391 en 2025 y 1 548 en 2026.")
    g_coya = grafico_medidas("barChart", F("obras", "empresa", nombre="Obra"),
                             [(m("Plazo COYA (meses)", "Plazo del contrato"), CONTEXTO), (m("Retraso COYA (meses)", "Retraso"), ROJO)],
                             titulo="Enlace COYA 500 kV: 46 meses que fueron 66",
                             subtitulo="Meses desde la firma del contrato (enero de 2018) hasta que operó (julio de 2023).",
                             alt="Barra apilada: 46 meses de plazo y 20 de retraso.",
                             filtros=[L.filtro_valores(TIPO_OBRA, ["Obra con retraso"])])
    g_coya["objects"]["categoryAxis"] = [props(show=lit(False))]
    g_coya["objects"]["labels"] = [props(show=lit(True), fontSize=lit(14), color=color(L.TXT1))]
    lado = [g_acu, g_coya]
    return hallazgo(4, "h4", "H4 · Renovables vs. red",
                    "La generación renovable creció más rápido que la red que debe llevar esa energía",
                    "Centrales nuevas por año y tipo (lista de operación comercial del COES) frente a las obras de transmisión clave y sus fechas.",
                    kpis, g1, g2, lado)


def pagina_h5() -> tuple[str, str, list]:
    cmg = m("CMg Lima", "Costo marginal en Lima")
    g1 = L.grafico("columnChart", ANIO, cmg, color_unico=FOCO, colores_categoria={2026: ROJO}, eje_categorico=True,
                   orden=L.orden_por(ANIO, desc=False), filtros=[L.filtro_valores(ANIO, ANIOS)],
                   titulo="¿Cuánto costó la energía en Lima cada año?",
                   subtitulo="Costo marginal promedio en Santa Rosa 220 kV (S/./MWh). En rojo, 2026 (enero a noviembre).",
                   alt="Columnas del costo marginal promedio en Lima por año: 34 en 2020, 273 en 2023 y 259 en 2026.")
    g2 = L.grafico("lineChart", INICIO_MES, cmg, color_unico=FOCO, con_etiquetas=False, eje_valor=True,
                   orden=L.orden_por(INICIO_MES, desc=False), filtros=[L.filtro_valores(ANIO, ANIOS)],
                   titulo="Mes a mes",
                   subtitulo="Costo marginal promedio por mes (S/./MWh)",
                   alt="Línea mensual del costo marginal en Lima, 2020 a 2026.")
    kpis = [kpi(cmg, "Costo marginal en Lima, 2020", "El más bajo del periodo (S/./MWh)", FOCO, anio_es(2020)),
            kpi(cmg, "Costo marginal en Lima, 2023", "El más alto: unas 8 veces 2020", FOCO, anio_es(2023)),
            kpi(cmg, "Costo marginal en Lima, 2026", "Enero a noviembre: casi tan alto como 2023", ROJO, anio_es(2026))]
    def par(medida: F, titulo: str, sub: str, alt: str, *extra: dict) -> dict:
        return L.grafico("barChart", ANIO, medida, color_unico=CONTEXTO, colores_categoria={2026: ROJO}, eje_categorico=True,
                         orden=L.orden_por(ANIO, desc=False), filtros=[anio_es(2023, 2026), *extra],
                         titulo=titulo, subtitulo=sub, alt=alt)
    lado = [par(cmg, "Costo marginal en Lima (S/./MWh)", "Parecido en los dos años", "Barras: 273 en 2023 y 259 en 2026."),
            par(m("Horas con Congestión"), "Horas con congestión", "Casi el triple",
                "Barras: 373 horas en 2023 y 1 030 en 2026."),
            par(m("Sobrecosto Norte (M S/)"), "Sobrecosto del norte (millones S/)", "Unas 24 veces más",
                "Barras: 12 millones en 2023 y 298 en 2026.")]
    return hallazgo(5, "h5", "H5 · El precio de referencia",
                    "El precio de la energía cambia mucho de un año a otro: hay que comparar sobrecostos con cuidado",
                    "Costo marginal promedio en Santa Rosa 220 kV (Lima), la barra de referencia del sistema (S/./MWh).",
                    kpis, g1, g2, lado)


# ---------------------------------------------------------------- Cierre (storytelling)
def pagina_historia(c: dict) -> tuple[str, str, list]:
    titulo = texto_rico([[("k", "CIERRE · LA RECOMENDACIÓN")],
                         [("tb", "Acelerar la transmisión hacia el norte: "),
                          ("t", "en 2026 la congestión le costó a la demanda del norte "),
                          ("tr", f"S/ {c['norte_2026']:.0f} millones"),
                          ("t", ", " + f"{c['veces_norte']:.1f}".replace(".", ",") + " veces más que en 2025")]],
                        "Título con el mensaje y la acción.")
    norte = m("Sobrecosto Norte (M S/)")
    tarjetas = [
        kpi(norte, "Sobrecosto del norte, 2026 (millones S/)", f"En 2025 fueron S/ {c['norte_2025']:.0f} M", ROJO, anio_es(2026)),
        kpi(norte, "Solo mayo y junio de 2026 (millones S/)", "Se saturó Carabayllo–Chimbote 500 kV", ROJO,
            anio_es(2026), L.filtro_valores(F("dim_fecha", "Mes"), [5, 6])),
        kpi(m("Retraso COYA (meses)"), "Meses de retraso del enlace COYA 500 kV",
            "Las líneas de 500 kV al norte, previstas para 2026, siguen en obra", FOCO)]
    for t in tarjetas:
        t["objects"]["value"][0]["properties"]["fontSize"] = lit(44)
        t["visualContainerObjects"]["padding"] = [props(top=lit(20), bottom=lit(20), left=lit(20), right=lit(20))]
    for t in tarjetas[:2]:
        t["objects"]["value"][0]["properties"]["fontColor"] = color(ROJO_TXT)
    chart = L.grafico("columnChart", FECHA_MES_COSTO, m("Sobrecosto Congestión (M S/)", "Sobrecosto (millones S/)"),
                      serie=PERIODO_COSTO, colores_serie={"2020–2025": CONTEXTO, "2026": ROJO}, con_etiquetas=False,
                      eje_valor=True, orden=L.orden_por(FECHA_MES_COSTO, desc=False),
                      filtros=[L.filtro_valores(ZONA, ["Norte"])],
                      titulo="Sobrecosto mensual por congestión para la demanda del norte (millones S/)",
                      subtitulo="2020–2026. Estimado: congestión en Trujillo 220 kV × energía del área norte. No es cifra oficial.", alt="Columnas por mes del sobrecosto estimado de la congestión para el norte, "
                                                               "2020-2026; en rojo 2026, con un pico en mayo y junio.")
    chart["objects"]["legend"] = [props(show=lit(False))]
    nota = texto_rico([[("pb", "May–jun 2026: "), ("p", "se satura Carabayllo–Chimbote 500 kV; el MINEM dicta medidas temporales")]],
                      "Anotación del pico de mayo y junio de 2026")
    nota["visualContainerObjects"]["background"] = [props(show=lit(True), color=color("#FFFFFF"), transparency=lit(0))]
    v = [("titulo", (48, 32, 1824, 104), titulo),
         *[(f"cifra{i}", (48, 160 + i * 304, 536, 280), t) for i, t in enumerate(tarjetas)],
         ("grafico", (608, 160, 1264, 888), chart),
         ("nota1", (1200, 252, 448, 68), nota)]
    return "historia", "Cierre · Recomendación", v


def cifras() -> dict:
    s = pd.read_csv(PROC / "pbi_cmg_mes_sistema.csv")
    a = s.groupby("anio").agg(dif=("diferencia_max_min", "mean"), horas=("horas_congestion", "sum"))
    base = a.loc[2021:2024, "dif"].mean()
    z = pd.read_csv(PROC / "pbi_costo_congestion_zona.csv")
    nz = z[z["zona"] == "Norte"]
    norte_2026 = nz[nz["anio_mes"].str.startswith("2026")]["costo_cong_soles"].sum() / 1e6
    norte_mayjun = nz[nz["anio_mes"].isin(["2026-05", "2026-06"])]["costo_cong_soles"].sum() / 1e6
    norte_2025 = nz[nz["anio_mes"].str.startswith("2025")]["costo_cong_soles"].sum() / 1e6
    return {"norte_2025": norte_2025, "veces_norte": norte_2026 / norte_2025, "norte_2026": norte_2026, "norte_mayjun": norte_mayjun, "dif_2026": a.loc[2026, "dif"], "dif_base": base, "veces": a.loc[2026, "dif"] / base,
            "horas_2026": a.loc[2026, "horas"], "horas_2023": a.loc[2023, "horas"]}


def plataforma(carpeta: Path, tipo: str) -> None:
    """Archivo .platform (lo exige el validador de PBIR y la integración con Git de Fabric)."""
    L.escribir_json(carpeta / ".platform", {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/gitIntegration/platformProperties/2.0.0/schema.json",
        "metadata": {"type": tipo, "displayName": NOMBRE},
        "config": {"version": "2.0", "logicalId": tag("platform", tipo)}})


def reporte(c: dict) -> None:
    if RP.exists():
        shutil.rmtree(RP)
    d = RP / "definition"
    plataforma(RP, "Report")
    L.escribir_json(RP / "definition.pbir", {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definitionProperties/2.0.0/schema.json",
        "version": "4.0", "datasetReference": {"byPath": {"path": f"../{NOMBRE}.SemanticModel"}}})
    L.escribir_json(d / "version.json", {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/versionMetadata/1.0.0/schema.json",
        "version": "2.0.0"})
    shared = RP / "StaticResources" / "SharedResources" / "BaseThemes"
    shared.mkdir(parents=True, exist_ok=True)
    shutil.copy(BASE_THEME_SRC, shared / BASE_THEME_SRC.name)
    t = L.tema()
    nombre_tema = f"COESCongestion-{L.hid(json.dumps(t, sort_keys=True, ensure_ascii=False), n=8)}.json"
    t["name"] = nombre_tema
    L.escribir_json(RP / "StaticResources" / "RegisteredResources" / nombre_tema, t)
    version = {"visual": "2.11.0", "report": "3.4.0", "page": "2.3.1"}
    L.escribir_json(d / "report.json", {
        "$schema": L.SCH_REPORT,
        "themeCollection": {
            "baseTheme": {"name": L.BASE_TEMA, "reportVersionAtImport": version, "type": "SharedResources"},
            "customTheme": {"name": nombre_tema, "reportVersionAtImport": version, "type": "RegisteredResources"}},
        "settings": {"useEnhancedTooltips": False},
        "resourcePackages": [
            {"name": "SharedResources", "type": "SharedResources",
             "items": [{"name": L.BASE_TEMA, "path": f"BaseThemes/{L.BASE_TEMA}.json", "type": "BaseTheme"}]},
            {"name": "RegisteredResources", "type": "RegisteredResources",
             "items": [{"name": nombre_tema, "path": nombre_tema, "type": "CustomTheme"}]}]})
    orden = []
    paginas = (pagina_exploracion(c), pagina_detalle(), pagina_fallas(), pagina_h1(), pagina_h2(c), pagina_h3(c), pagina_h4(),
               pagina_h5(), pagina_historia(c))
    for clave, nombre, visuales in paginas:
        pid = L.hid("page", clave)
        orden.append(pid)
        L.escribir_json(d / "pages" / pid / "page.json", {
            "$schema": L.SCH_PAGE, "name": pid, "displayName": nombre, "displayOption": "FitToPage",
            "height": L.H, "width": L.W,
            "objects": {"background": [props(color=color(L.FONDO_PAGINA), transparency=lit(0))],
                        "outspace": [props(color=color(L.FONDO_PAGINA), transparency=lit(0))]}})
        for i, (vid, pos, vis) in enumerate(visuales, start=1):
            nv = L.hid("visual", clave, vid)
            vj = L.visual(nv, pos, i, vis)
            L.escribir_json(d / "pages" / pid / "visuals" / nv / "visual.json", vj)
    L.escribir_json(d / "pages" / "pages.json", {"$schema": L.SCH_PAGES, "pageOrder": orden,
                                                 "activePageName": orden[0]})


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ruta", default=RUTA_DEFECTO, help="carpeta de los CSV pbi_*.csv, terminada en \\")
    a = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    L.escribir_json(OUT / f"{NOMBRE}.pbip", {
        "$schema": "https://developer.microsoft.com/json-schemas/fabric/pbip/pbipProperties/1.0.0/schema.json",
        "version": "1.0", "artifacts": [{"report": {"path": f"{NOMBRE}.Report"}}],
        "settings": {"enableAutoRecovery": True}})
    modelo(a.ruta)
    c = cifras()
    reporte(c)
    print("cifras:", {k: round(v, 1) for k, v in c.items()})
    print("listo:", OUT / f"{NOMBRE}.pbip")


if __name__ == "__main__":
    main()
