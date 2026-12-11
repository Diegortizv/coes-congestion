// Presentación del proyecto final: congestión de la transmisión eléctrica en el Perú.
const pptxgen = require("pptxgenjs");
const path = require("path");

const IMG = process.argv[2];           // carpeta con capturas recortadas del dashboard
const OUT = process.argv[3];           // ruta del .pptx
const img = (n) => path.join(IMG, n + ".png");

const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE";           // 13.33 x 7.5 in
pres.title = "El precio de no construir a tiempo";
pres.theme = { headFontFace: "Calibri", bodyFontFace: "Calibri" };

const FOCO = "2F3E4E", ROJO = "D93A3B", GRIS = "5C6670", CLARO = "F3F4F6", BORDE = "D5D9DE", BLANCO = "FFFFFF";
const W = 13.33;

pres.defineSlideMaster({
  title: "PORTADA", background: { color: FOCO },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.7, y: 2.2, w: 11.9, h: 1.4, fontSize: 44, bold: true, color: BLANCO, valign: "top" }, text: "" } }],
});
pres.defineSlideMaster({
  title: "CONTENIDO", background: { color: BLANCO },
  objects: [{ placeholder: { options: { name: "title", type: "title", x: 0.6, y: 0.35, w: 12.1, h: 0.95, fontSize: 28, bold: true, color: FOCO, valign: "top" }, text: "" } }],
  slideNumber: { x: 12.4, y: 7.0, w: 0.6, h: 0.3, fontSize: 10, color: GRIS },
});

const tb = (s, text, o) => s.addText(text, Object.assign({ isTextBox: true, margin: 0, fontFace: "Calibri", color: FOCO, fontSize: 16, valign: "top" }, o));
const box = (s, x, y, w, h, fill, line) => s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color: fill }, line: { color: line || fill, width: 1 } });
const contenido = (titulo, seccion) => { const s = pres.addSlide({ masterName: "CONTENIDO", sectionTitle: seccion }); s.addText(titulo, { placeholder: "title" }); return s; };

// ---------- 1. Portada ----------
pres.addSection({ title: "Apertura" });
let s = pres.addSlide({ masterName: "PORTADA", sectionTitle: "Apertura" });
tb(s, "CMT8002 · COMUNICACIÓN EFECTIVA Y STORYTELLING CON DATOS · PROYECTO FINAL", { x: 0.7, y: 1.4, w: 11, h: 0.4, fontSize: 13, color: "C9D1D9", bold: true, charSpacing: 1 });
s.addText("El precio de no construir a tiempo", { placeholder: "title" });
tb(s, "Congestión de la transmisión eléctrica en el Perú, 2020–2026", { x: 0.7, y: 3.35, w: 11, h: 0.5, fontSize: 22, color: "C9D1D9" });
tb(s, "S/ 298 millones", { x: 0.7, y: 4.6, w: 7, h: 0.9, fontSize: 54, bold: true, color: "FF6B6B" });
tb(s, "le costó la congestión a la demanda del norte en 2026 (estimado, enero a noviembre)", { x: 0.7, y: 5.5, w: 8, h: 0.5, fontSize: 16, color: "C9D1D9" });
s.addNotes("Persona 1. Apertura: no empezar con la agenda, empezar con la cifra. 'Este año, un problema que casi nadie ve le costó al norte del país unos 298 millones de soles. Les vamos a contar qué es, de dónde sale y qué haríamos.'");

// ---------- 2. La idea en una imagen ----------
s = contenido("Cuando la carretera de la electricidad se llena, cada zona paga un precio distinto", "Apertura");
box(s, 0.8, 2.0, 4.3, 3.0, CLARO, BORDE);
tb(s, "Centro y sur", { x: 1.1, y: 2.25, w: 3.8, h: 0.5, fontSize: 22, bold: true });
tb(s, [{ text: "Energía barata: gas, agua, sol", options: { breakLine: true } }, { text: "Sobra energía que no puede salir", options: { breakLine: true } }, { text: "Precio local más bajo" }], { x: 1.1, y: 2.9, w: 3.8, h: 1.6, fontSize: 16, paraSpaceAfter: 6 });
box(s, 8.2, 2.0, 4.3, 3.0, "FCEBEB", ROJO);
tb(s, "Norte", { x: 8.5, y: 2.25, w: 3.8, h: 0.5, fontSize: 22, bold: true, color: ROJO });
tb(s, [{ text: "Demanda en crecimiento", options: { breakLine: true } }, { text: "No llega toda la energía barata", options: { breakLine: true } }, { text: "Precio local más alto" }], { x: 8.5, y: 2.9, w: 3.8, h: 1.6, fontSize: 16, paraSpaceAfter: 6 });
s.addShape(pres.shapes.RIGHT_ARROW, { x: 5.35, y: 3.15, w: 2.6, h: 0.7, fill: { color: ROJO }, line: { color: ROJO } });
tb(s, "La línea se llena", { x: 5.2, y: 2.45, w: 2.9, h: 0.4, fontSize: 16, bold: true, align: "center" });
tb(s, "Carabayllo–Chimbote 500 kV, mayo–junio 2026", { x: 5.1, y: 4.0, w: 3.1, h: 0.6, fontSize: 13, color: GRIS, align: "center" });
tb(s, "Eso es la congestión: la red de transmisión no alcanza para llevar la energía barata adonde se necesita, y el precio se parte en dos.", { x: 0.8, y: 5.5, w: 11.7, h: 0.8, fontSize: 18 });
s.addNotes("Persona 1. Analogía de la carretera. Señalar que el centro sale con sobrecosto negativo y el norte con positivo: es la misma línea vista desde los dos lados.");

// ---------- 3. Dataset ----------
pres.addSection({ title: "Datos y preguntas" });
s = contenido("El dataset: cinco fuentes públicas del COES, de enero 2020 a noviembre 2026", "Datos y preguntas");
const stats = [
  ["83 meses", "de costos marginales revisados por barra (total, energía y congestión)"],
  ["266 barras", "puntos de la red con precio propio cada 30 minutos"],
  ["121 248", "medias horas analizadas"],
  ["2 531 días", "de demanda por zona (Norte, Centro, Sur), informe diario IEOD"],
  ["14 817", "eventos relevantes: desconexiones, recierres y fallas"],
  ["163 obras", "de transmisión integradas y 268 centrales en operación comercial"],
];
stats.forEach(([n, d], i) => {
  const x = 0.6 + (i % 3) * 4.1, y = 1.6 + Math.floor(i / 3) * 2.15;
  box(s, x, y, 3.85, 1.9, CLARO, BORDE);
  tb(s, n, { x: x + 0.25, y: y + 0.2, w: 3.4, h: 0.7, fontSize: 30, bold: true, color: i === 0 ? ROJO : FOCO });
  tb(s, d, { x: x + 0.25, y: y + 0.95, w: 3.4, h: 0.85, fontSize: 14, color: GRIS });
});
tb(s, "Fuente: portal del COES (costos marginales, IEOD, eventos relevantes, nuevos proyectos). Diciembre 2026 aún no tiene reporte final.", { x: 0.6, y: 6.05, w: 12, h: 0.4, fontSize: 12, color: GRIS });
s.addNotes("Persona 1. Explicar el contenido del dataset (lo pide el entregable). Barra = punto de conexión de la red. Media hora = unidad del mercado.");

// ---------- 4. Cómo se lee el dato ----------
s = contenido("Cada media hora, el precio de cada barra tiene dos partes: energía y congestión", "Datos y preguntas");
const piezas = [["Costo marginal", "precio en la barra (S/./MWh)", FOCO, BLANCO], ["Energía", "costo de producir; casi igual en todo el país", CLARO, FOCO], ["Congestión", "la parte que se debe a líneas llenas", "FCEBEB", ROJO]];
piezas.forEach(([t, d, f, c], i) => {
  const x = 0.6 + i * 4.3;
  box(s, x, 1.7, 3.6, 1.6, f, i === 0 ? f : BORDE);
  tb(s, t, { x: x + 0.25, y: 1.9, w: 3.1, h: 0.5, fontSize: 24, bold: true, color: c });
  tb(s, d, { x: x + 0.25, y: 2.5, w: 3.1, h: 0.7, fontSize: 14, color: i === 0 ? "C9D1D9" : GRIS });
  if (i < 2) tb(s, i === 0 ? "=" : "+", { x: x + 3.65, y: 2.1, w: 0.6, h: 0.7, fontSize: 36, bold: true, align: "center" });
});
tb(s, [
  { text: "Congestión positiva: ", options: { bold: true, color: ROJO } }, { text: "la energía no llega y la zona paga más.", options: { breakLine: true } },
  { text: "Congestión negativa: ", options: { bold: true } }, { text: "la energía queda atrapada y la zona paga menos.", options: { breakLine: true } },
  { text: "Hora con congestión: ", options: { bold: true } }, { text: "alguna barra con 1 S/./MWh o más de componente de congestión.", options: { breakLine: true } },
  { text: "Sobrecosto (estimado): ", options: { bold: true } }, { text: "congestión en una barra representativa × energía consumida por la zona. No es cifra oficial." },
], { x: 0.6, y: 3.8, w: 12, h: 2.4, fontSize: 18, paraSpaceAfter: 10 });
s.addNotes("Persona 1. Analogía de la feria: el precio lo fija el último vendedor que hace falta. Decir la limitación del sobrecosto desde ya.");

// ---------- 5. Preguntas del negocio ----------
s = contenido("Seis preguntas del negocio guiaron el análisis", "Datos y preguntas");
const filas = [
  ["1", "¿Cuánto ha crecido la congestión entre 2020 y 2026?", "Exploración (horas por mes) · H1"],
  ["2", "¿En qué barras y corredores se concentra?", "Exploración (barras clave) · Detalle por barra · H1"],
  ["3", "¿Cuánto encarece la energía para cada zona?", "Exploración (sobrecosto, precio en Lima) · H2 · H3 · H5"],
  ["4", "¿Se relaciona con las fallas en la red troncal?", "Exploración (fallas) · 3. Fallas y congestión"],
  ["5", "¿Qué pasó con la generación nueva y las obras de transmisión?", "Exploración (MW nuevos) · H4"],
  ["6", "¿En qué meses y horas aparece?", "Exploración (horas por mes, mapa de calor por hora) · H3"],
];
const hdr = (t) => ({ text: t, options: { bold: true, color: BLANCO, fill: { color: FOCO } } });
s.addTable([[hdr("#"), hdr("Pregunta"), hdr("Dónde se responde en el dashboard")],
  ...filas.map(([n, p, d]) => [{ text: n, options: { bold: true, color: ROJO } }, p, { text: d, options: { color: GRIS } }])],
  { x: 0.6, y: 1.55, w: 12.1, colW: [0.6, 6.2, 5.3], fontFace: "Calibri", fontSize: 16, color: FOCO, rowH: 0.62, valign: "middle", border: { type: "solid", pt: 0.75, color: BORDE }, margin: 0.08 });
s.addNotes("Persona 1. Las preguntas salen del negocio: quien planifica la transmisión quiere saber cuánto cuesta no construir a tiempo, dónde y cuándo.");

// ---------- 6. Maqueta exploratorio ----------
pres.addSection({ title: "Maqueta" });
s = contenido("Maqueta del dashboard exploratorio: cada visual responde una pregunta", "Maqueta");
const wf = (x, y, w, h, t, q, rojo) => {
  box(s, x, y, w, h, rojo ? "FCEBEB" : CLARO, rojo ? ROJO : BORDE);
  tb(s, q, { x: x + 0.12, y: y + 0.1, w: w - 0.24, h: 0.3, fontSize: 12, bold: true, color: ROJO });
  tb(s, t, { x: x + 0.12, y: y + 0.4, w: w - 0.24, h: h - 0.5, fontSize: 13, color: FOCO });
};
wf(0.6, 1.45, 6.0, 0.7, "Título: ¿Dónde y cuándo se congestiona la red?", "Encabezado");
wf(6.75, 1.45, 3.6, 0.7, "Filtro por año", "Filtro");
wf(10.5, 1.45, 2.2, 0.7, "Filtro por corredor", "Filtro");
[["Horas con congestión", "P1"], ["Brecha de precios", "P3"], ["Precio en Lima", "P3"], ["Fallas red troncal", "P4"], ["Sobrecosto del norte", "P3"]]
  .forEach(([t, q], i) => wf(0.6 + i * 2.44, 2.3, 2.3, 0.95, "Tarjeta: " + t, q, i === 4));
wf(0.6, 3.4, 7.2, 1.55, "Columnas por mes: horas con congestión; 2025–2026 en rojo", "P1 · P6");
wf(7.95, 3.4, 4.75, 1.55, "Barras horizontales: barras clave más congestionadas, color = corredor", "P2");
wf(0.6, 5.1, 4.75, 1.4, "Columnas apiladas: MW de centrales nuevas por año y tipo", "P5");
wf(5.5, 5.1, 7.2, 1.4, "Mapa de calor: congestión por barra clave y hora del día", "P6");
tb(s, "Páginas de apoyo: 2. Detalle por barra (P2) y 3. Fallas y congestión (P4).", { x: 0.6, y: 6.65, w: 11.5, h: 0.35, fontSize: 13, color: GRIS });
s.addNotes("Persona 1. La maqueta se dibujó antes de construir: cada caja dice qué pregunta responde. Rojo = la cifra del problema.");

// ---------- 7. Maqueta hallazgos y storytelling ----------
s = contenido("Maqueta de los hallazgos y del dashboard aclaratorio", "Maqueta");
tb(s, "Página de hallazgo (H1 a H5, misma estructura)", { x: 0.6, y: 1.4, w: 6, h: 0.4, fontSize: 16, bold: true });
wf(0.6, 1.9, 6.1, 0.7, "Título que ya dice la conclusión", "HALLAZGO n DE 5");
[0, 1, 2].forEach((i) => wf(0.6 + i * 1.47, 2.75, 1.37, 0.85, "Tarjeta", "Cifra", i === 2));
wf(0.6, 3.75, 4.3, 1.5, "Gráfico principal", "Responde la pregunta");
wf(0.6, 5.4, 4.3, 1.1, "Gráfico de detalle", "Cuándo o dónde");
wf(5.05, 2.75, 1.65, 3.75, "Panel guía: qué muestra, cómo leerlo, cifra, defensa, limitación", "Apoyo");
tb(s, "Dashboard aclaratorio (storytelling)", { x: 7.2, y: 1.4, w: 5.5, h: 0.4, fontSize: 16, bold: true });
wf(7.2, 1.9, 5.5, 0.9, "Acción + cifra: «Acelerar la transmisión hacia el norte: S/ 298 M en 2026»", "Mensaje", true);
wf(7.2, 2.95, 1.9, 3.55, "Cifras clave en rojo y texto breve", "Contexto");
wf(9.25, 2.95, 3.45, 3.55, "Un solo gráfico: sobrecosto mensual del norte, años previos en gris, 2026 en rojo, anotación del pico", "Gráfico", true);
s.addNotes("Persona 1 (o 5 al cierre). Mostrar que la estructura se repite para que el público no se pierda.");

// ---------- 8. Dashboard exploratorio ----------
pres.addSection({ title: "Dashboards" });
s = contenido("Dashboard exploratorio: dónde y cuándo se congestiona la red", "Dashboards");
s.addImage({ path: img("1. Exploración"), x: 0.9, y: 1.4, w: 9.6, h: 5.6, sizing: { type: "contain", w: 9.6, h: 5.6 } });
tb(s, [{ text: "Demo en vivo", options: { bold: true, color: ROJO, breakLine: true } }, { text: "Filtrar 2026 y ver cómo cambian las tarjetas", options: { breakLine: true } }, { text: "Señalar la U en las horas por mes", options: { breakLine: true } }, { text: "Mapa de calor: a qué hora aparece" }], { x: 10.75, y: 1.5, w: 2.2, h: 3.5, fontSize: 15, paraSpaceAfter: 10 });
s.addNotes("Persona 1. Pasar a Power BI. Pestaña 1 y luego pestaña 2 (Trujillo 220 ya elegida). La pestaña 3 la muestra la persona 2 si hay tiempo o se menciona como respuesta a la pregunta 4.");

// ---------- 9. Hallazgos ----------
s = contenido("Cinco hallazgos, una historia: la red no siguió el ritmo y el norte pagó", "Dashboards");
const hall = [["H1", "1 030 h", "de congestión en 2026; la U volvió, ahora en la red troncal", "Persona 2"],
  ["H2", "S/ 298 M", "le costó al norte en 2026; S/ 224 M solo en mayo–junio", "Persona 3"],
  ["H5", "273 vs 259", "S/./MWh en Lima en 2023 y 2026: con precio parecido, el sobrecosto fue 24 veces mayor", "Persona 3"],
  ["H3", "141", "S/./MWh de brecha promedio en 2026, por episodios extremos", "Persona 4"],
  ["H4", "1 548 MW", "eólicos y solares en 2023–2026; las líneas al norte siguen en obra", "Persona 5"]];
hall.forEach(([h, n, d, p], i) => {
  const x = 0.6 + i * 2.46;
  box(s, x, 1.6, 2.3, 3.9, i === 1 ? "FCEBEB" : CLARO, i === 1 ? ROJO : BORDE);
  tb(s, h, { x: x + 0.2, y: 1.8, w: 1.9, h: 0.4, fontSize: 14, bold: true, color: GRIS });
  tb(s, n, { x: x + 0.2, y: 2.25, w: 1.95, h: 0.7, fontSize: 26, bold: true, color: i === 1 ? ROJO : FOCO, fit: "shrink" });
  tb(s, d, { x: x + 0.2, y: 3.05, w: 1.9, h: 1.9, fontSize: 14, color: FOCO });
  tb(s, p, { x: x + 0.2, y: 5.05, w: 1.9, h: 0.3, fontSize: 12, color: GRIS });
});
tb(s, [{ text: "Pregunta 4: ", options: { bold: true } }, { text: "las fallas no lo explican. En mayo–junio 2026, el pico de congestión, hubo 27 fallas en la red troncal frente a 95 en enero–febrero; mes a mes la correlación es 0,02." }], { x: 0.6, y: 5.8, w: 12.1, h: 0.8, fontSize: 15 });
s.addNotes("Mapa de la segunda parte. Orden: H1 (persona 2), H2 y H5 (persona 3), H3 (persona 4), H4 y cierre (persona 5). Cada uno maneja su pestaña.");

// ---------- 10. Storytelling: 4 pasos ----------
s = contenido("Dashboard aclaratorio: los 4 pasos del data storytelling", "Dashboards");
s.addImage({ path: img("Cierre · Recomendación"), x: 0.6, y: 1.45, w: 6.6, h: 3.9, sizing: { type: "contain", w: 6.6, h: 3.9 } });
const pasos = [["1", "Mensaje y acción", "El título dice la acción y la cifra: «Acelerar la transmisión hacia el norte», S/ 298 M."],
  ["2", "Gráfico adecuado", "Columnas por mes: muestran el salto en el tiempo y el pico de mayo–junio de 2026."],
  ["3", "Eliminar el desorden", "Un solo gráfico, sin leyenda, cuadrícula tenue, años previos en gris."],
  ["4", "Capturar la atención", "Rojo solo para 2026, anotación del pico y cifras grandes en rojo."]];
pasos.forEach(([n, t, d], i) => {
  const y = 1.45 + i * 1.3;
  s.addShape(pres.shapes.OVAL, { x: 7.55, y, w: 0.55, h: 0.55, fill: { color: i === 3 ? ROJO : FOCO }, line: { color: i === 3 ? ROJO : FOCO } });
  tb(s, n, { x: 7.55, y: y + 0.08, w: 0.55, h: 0.4, fontSize: 18, bold: true, color: BLANCO, align: "center" });
  tb(s, t, { x: 8.3, y, w: 4.4, h: 0.4, fontSize: 17, bold: true });
  tb(s, d, { x: 8.3, y: y + 0.42, w: 4.4, h: 0.8, fontSize: 14, color: GRIS });
});
tb(s, "Prueba de los 5 segundos: el mensaje se entiende sin que nadie lo explique.", { x: 0.6, y: 5.6, w: 6.6, h: 0.8, fontSize: 14, color: GRIS });
s.addNotes("Persona 5, después del H4. Recorrer los 4 pasos señalando la pestaña Cierre en Power BI.");

// ---------- 11. Recomendación ----------
pres.addSection({ title: "Cierre" });
s = pres.addSlide({ masterName: "PORTADA", sectionTitle: "Cierre" });
tb(s, "RECOMENDACIÓN", { x: 0.7, y: 1.2, w: 6, h: 0.4, fontSize: 14, bold: true, color: "FF6B6B", charSpacing: 1 });
s.addText("Construir tarde también cuesta: aceleremos la transmisión hacia el norte", { placeholder: "title" });
const acc = ["Priorizar las líneas de 500 kV al norte que ya están en el Plan de Transmisión", "Seguir la fecha prevista frente a la real de cada obra, como hicimos con COYA (20 meses tarde)", "Medir la congestión cada mes con este tablero: cada mes de retraso tiene un costo"];
acc.forEach((t, i) => {
  const x = 0.7 + i * 4.05;
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y: 4.2, w: 3.8, h: 2.0, rectRadius: 0.08, fill: { color: "3B4C5E" }, line: { color: "3B4C5E" } });
  tb(s, String(i + 1), { x: x + 0.25, y: 4.35, w: 0.6, h: 0.5, fontSize: 24, bold: true, color: "FF6B6B" });
  tb(s, t, { x: x + 0.25, y: 4.9, w: 3.3, h: 1.2, fontSize: 15, color: BLANCO });
});
s.addNotes("Persona 5. Cierre memorable: volver a la cifra de la apertura. 'Empezamos con 298 millones. Esa es la cuenta de un año sin las líneas que estaban previstas.'");

// ---------- 12. Reflexión del equipo ----------
s = contenido("Reflexión del equipo: cómo trabajamos y qué aprendimos", "Cierre");
const refl = [["Acuerdo clave", "Un responsable por pestaña del dashboard, un guion común con frases de transición y un glosario compartido para hablar igual."],
  ["Decisión difícil", "¿Contar la historia con la brecha de precios o con el sobrecosto? Hecho: la brecha mezcla redes locales. Acordamos: el sobrecosto del norte como mensaje y la brecha como apoyo."],
  ["Aprendizaje", "Separar hechos de interpretaciones y decir la limitación antes de que la pregunten. Lo aplicaríamos en reportes de obra y de avance."]];
refl.forEach(([t, d], i) => {
  const x = 0.6 + i * 4.1;
  box(s, x, 1.6, 3.85, 4.3, CLARO, BORDE);
  tb(s, t, { x: x + 0.25, y: 1.85, w: 3.4, h: 0.5, fontSize: 20, bold: true, color: i === 1 ? ROJO : FOCO });
  tb(s, d, { x: x + 0.25, y: 2.5, w: 3.4, h: 3.2, fontSize: 15 });
});
tb(s, "Unos 3 minutos. Cada integrante puede explicar su aporte.", { x: 0.6, y: 6.15, w: 12, h: 0.4, fontSize: 13, color: GRIS });
s.addNotes("EDITAR CON SU EXPERIENCIA REAL antes de presentar: los textos son una propuesta a partir de decisiones reales del proyecto. La rúbrica pide ejemplos concretos: quién pidió qué, qué se acordó, cómo se resolvió.");

// ---------- 13. Preguntas ----------
s = pres.addSlide({ masterName: "PORTADA", sectionTitle: "Cierre" });
s.addText("Gracias. ¿Preguntas?", { placeholder: "title" });
[["S/ 298 M", "sobrecosto del norte, 2026"], ["1 030 h", "con congestión, 2026"], ["20 meses", "de retraso de COYA 500 kV"]].forEach(([n, d], i) => {
  tb(s, n, { x: 0.7 + i * 4.05, y: 4.3, w: 3.8, h: 0.8, fontSize: 36, bold: true, color: i === 0 ? "FF6B6B" : BLANCO });
  tb(s, d, { x: 0.7 + i * 4.05, y: 5.1, w: 3.8, h: 0.5, fontSize: 15, color: "C9D1D9" });
});
s.addNotes("Todos. Si no saben una respuesta: 'no lo analizamos'. Ver la guía de presentadores.");

pres.writeFile({ fileName: OUT }).then((f) => console.log("escrito", f));
