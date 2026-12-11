# Guía para presentar: congestión de la transmisión eléctrica en el Perú

10 de diciembre de 2026 · Versión en línea (editable y con comentarios): https://claude.ai/artifact/VDiDyZMkVP8k6A5CmoKFXf

Esta guía da a los 5 integrantes lo necesario para presentar y defender el dashboard de congestión sin saber nada del sector eléctrico. Las cifras salen del proyecto (`findings.md` y el modelo de Power BI). Lo que es contexto general del Perú y no sale de nuestros datos va marcado **(contexto)**: conviene confirmarlo antes de presentar.

**Cómo usarla:** todos leen las secciones 1 a 5 (contexto, glosario, datos y dashboard). Después, cada uno estudia su bloque en "Reparto" y su hallazgo en "Los 5 hallazgos". Al final, todos repasan "Preguntas generales", "Cifras para memorizar" y "Limitaciones".

## El proyecto en 30 segundos

> Las líneas de transmisión son las «carreteras» de la electricidad. Cuando una se llena, la energía barata de un lado no llega al otro y en cada zona se paga un precio distinto. A eso se le llama **congestión**. Con los datos públicos del COES medimos cuánta hubo de 2020 a 2026 (enero a noviembre) y dónde. Contamos cinco cosas:
>
> 1. **La congestión volvió.** Bajó entre 2020 y 2022 y desde 2023 sube cada año: de 324 horas en 2022 a 1 030 en 2026.
> 2. **El norte pagó la cuenta.** En 2026 la congestión le costó a la demanda del norte unos **S/ 298 millones**, frente a S/ 35 millones en 2025. Solo mayo y junio suman S/ 224 millones.
> 3. **Las diferencias de precio entre zonas se dispararon.** La brecha promedio fue 141 S/./MWh en 2026, 2,5 veces la de 2021–2024.
> 4. **Las centrales llegaron antes que las líneas.** Entre 2023 y 2026 entraron 1 548 MW eólicos y solares. Las líneas de 500 kV hacia el norte previstas para 2026 siguen en obra.
> 5. **El precio de la energía cambia mucho entre años**, así que los sobrecostos se comparan con cuidado.
>
> Recomendación: acelerar la transmisión hacia el norte. Construir tarde también tiene un costo, y lo paga la demanda.

## Cómo funciona la electricidad en el Perú

La electricidad no se guarda: se produce en el mismo instante en que se consume. Por eso alguien tiene que coordinar, cada media hora, qué centrales encender y por qué líneas mandar la energía.

### El camino de la electricidad

1. **Generación.** Las centrales producen la energía: hidroeléctricas (agua de los ríos), térmicas (sobre todo gas de Camisea), eólicas (viento) y solares.
2. **Transmisión.** Líneas de alta tensión llevan la energía a cientos de kilómetros. Son las «autopistas» de la electricidad y el tema de este proyecto.
3. **Subestación.** Baja la tensión para que la energía entre a la ciudad.
4. **Distribución.** Las redes de la ciudad llevan la energía a cada casa, fábrica o mina.

### Los actores

| Actor | Qué hace | Por qué importa aquí |
| --- | --- | --- |
| **SEIN** (Sistema Eléctrico Interconectado Nacional) | La red que une casi todo el país en un solo sistema | Es lo que analizamos |
| **COES** (Comité de Operación Económica del SEIN) | Decide minuto a minuto qué centrales operan, buscando el menor costo, y calcula los precios | Publica todos nuestros datos |
| **MINEM** (Ministerio de Energía y Minas) | Define la política y aprueba y licita las obras de transmisión | Las obras que llegaron tarde (H4) y las medidas temporales de 2026 |
| **Osinergmin** | Regula tarifas y supervisa a las empresas **(contexto)** | Aparece si el jurado pregunta quién controla |

### La geografía, en una frase

**(contexto)** Buena parte de la energía barata se produce en el centro y el sur: gas de Camisea cerca de Lima, grandes hidroeléctricas en los Andes centrales, solares en el sur. La mayor demanda está en Lima y crece en el norte. El norte depende de unas pocas líneas largas que bajan por la costa desde Lima. Si esas líneas se llenan, el norte se queda corto.

El COES divide el SEIN en tres áreas: **Norte, Centro y Sur**. El proyecto usa esas tres zonas para el sobrecosto y agrupa las barras en «corredores» (Norte, Lima y centro, Costa Ica–Marcona, Sur, Oriente).

## La congestión y el costo marginal

La congestión es un atasco en una línea de transmisión: la línea ya lleva todo lo que puede y no cabe más energía. Su efecto se ve en el precio.

### El costo marginal: el precio de la energía en cada punto

Cada media hora el COES calcula, en cada **barra** (un punto de conexión de la red, normalmente una subestación), cuánto costaría producir un MWh más ahí. Ese es el **costo marginal**, en soles por MWh (S/./MWh).

Una analogía: en una feria, el precio del día lo fija el último vendedor que hace falta para atender a todos. Si hay que encender una central cara para cubrir la demanda, el precio sube para todos.

El COES publica el costo marginal separado en dos partes:

> **Costo marginal de una barra = componente de energía + componente de congestión**

- **Sin congestión**, todas las barras pagan casi lo mismo y el componente de congestión es cero.
- **Con congestión**, el precio se parte en dos. Del lado al que no llega la energía, el componente es **positivo** y el precio sube. Del lado donde la energía queda atrapada, es **negativo** y el precio baja.

Esquema simplificado del caso de 2026:

```
  CENTRO Y SUR                                            NORTE
  Energía barata: gas, agua, sol      La línea se llena    Demanda en crecimiento
  Sobra energía que no puede salir  ====================>  No llega toda la energía barata
  Precio local: más bajo            (Carabayllo–Chimbote   Precio local: más alto
  Congestión: componente negativo        500 kV)           Congestión: componente positivo
```

Por eso en el hallazgo 2 el norte tiene sobrecosto positivo y el centro y el sur, negativo: es la misma línea llena vista desde los dos lados.

### Quién paga

**(contexto)** El costo marginal es el precio del mercado mayorista de corto plazo, donde se liquidan las compras y ventas entre empresas. Una familia no lo paga directo en su recibo, pero influye en lo que pagan distribuidoras y grandes clientes. Nuestro «sobrecosto» es una estimación del tamaño del problema, no una factura.

### Tres medidas que conviene no confundir

- **MW (potencia) vs. MWh (energía).** El MW es como la velocidad de un auto y el MWh como los kilómetros recorridos. Una central de 100 MW que funciona 10 horas produce 1 000 MWh. Las centrales nuevas se miden en MW; los precios, en S/. por MWh.
- **kV (tensión).** Es como la presión del agua en una tubería: a más tensión, más energía viaja más lejos con menos pérdidas. 500 kV son las líneas más grandes del país (la red troncal); 220 kV, las principales regionales; 60 kV o menos, redes locales.
- **Horas con congestión.** En el proyecto, una media hora cuenta como congestionada si alguna barra tiene un componente de congestión de al menos 1 S/./MWh.

## Glosario

| Término | En una línea |
| --- | --- |
| Barra | Punto de conexión de la red, normalmente una subestación. Su nombre incluye la tensión: «Trujillo 220» es la barra de 220 kV de Trujillo. |
| Barra representativa | La barra que usamos como «termómetro» de una zona: Trujillo 220 (norte), Santa Rosa 220 (centro, Lima), Socabaya 220 (sur, Arequipa). |
| Brecha de precios | Diferencia, en el mismo instante, entre la barra más cara y la más barata del sistema. |
| Componente de congestión | La parte del costo marginal que se debe a líneas llenas. Positiva: la zona paga más. Negativa: paga menos. |
| Componente de energía | La parte del costo marginal que refleja el costo de producir; es casi igual en todo el país. |
| Corredor | Grupo de barras de una misma región de la red que agrupamos para el análisis (Norte, Lima y centro, Costa Ica–Marcona, Sur, Oriente). |
| Costo marginal (CMg) | Precio de la energía en una barra cada media hora, en S/./MWh. |
| COYA | Enlace de 500 kV Mantaro–Nueva Yanango–Carapongo. Ejemplo de obra que llegó unos 20 meses tarde. |
| Enlace Carabayllo–Chimbote 500 kV | Línea que lleva energía de Lima al norte; su saturación explica el pico de mayo–junio de 2026. |
| IEOD | Informe Ejecutivo de la Operación Diaria del COES; de ahí sale la demanda por zona. |
| Media hora | La unidad de tiempo del mercado: el COES calcula un precio cada 30 minutos (48 al día). |
| Mediana | El valor del medio: la mitad de los datos está por encima y la mitad por debajo. No se deja arrastrar por casos extremos, a diferencia del promedio. |
| Operación comercial | Fecha en que una central u obra empieza a operar formalmente en el mercado. |
| Plan de Transmisión | Documento oficial que define qué líneas se construyen y para cuándo. |
| Red troncal | Las líneas grandes (500 y 220 kV) que unen las regiones; la «columna vertebral» del SEIN. |
| Sistema aislado o radial | Red pequeña conectada por una sola línea; si esa línea se llena, su precio se dispara (caso Nazca 60 kV en H3). |
| Sobrecosto (estimado) | Componente de congestión en la barra representativa × energía que consumió la zona. Estimación propia, no oficial. |

## Los datos: de dónde salen y qué hicimos

Todo sale del portal público del COES; no hay datos inventados ni comprados. Cubren enero de 2020 a noviembre de 2026: diciembre de 2026 aún no tiene reporte final.

| Dato | Para qué lo usamos | Volumen |
| --- | --- | --- |
| Costos marginales revisados por barra (total, energía y congestión) | Horas con congestión, brecha de precios, precio en Lima | 83 meses · 121 248 medias horas · 266 barras |
| Demanda por zona (Norte, Centro, Sur) del informe diario IEOD | Multiplicar por la congestión para estimar el sobrecosto | 2 531 días |
| Eventos relevantes (fallas) | KPI de fallas en la red troncal | 14 817 eventos |
| Obras de transmisión integradas y centrales en operación comercial | MW nuevos y obras de 500 kV (H4) | 163 obras · 268 unidades |
| Fechas previstas de obras clave | Retraso de COYA y de las líneas al norte (H4) | Contratos del MINEM y prensa especializada |

### El proceso, en cuatro pasos

1. **Extracción.** Descargamos los reportes mensuales y diarios del portal del COES con scripts propios.
2. **Limpieza.** Scripts en Python ordenan los Excel en tablas: una fila por barra y media hora, por zona y día, por evento.
3. **Resumen.** Agrupamos por mes, hora, barra y zona para que Power BI cargue tablas livianas.
4. **Dashboard.** Un script genera el proyecto de Power BI completo, así cualquiera lo reconstruye igual.

### Tres decisiones que conviene saber explicar

- **Umbral de 1 S/./MWh.** Una media hora cuenta como congestionada si alguna barra tiene al menos 1 S/./MWh de componente de congestión. Con otro umbral cambian las horas, pero no la forma de la curva.
- **Barras representativas.** Para el sobrecosto usamos una barra por zona: Trujillo 220 (norte), Santa Rosa 220 (centro) y Socabaya 220 (sur).
- **Datos revisados finales.** Usamos la versión definitiva de los costos marginales, no la preliminar del día.

## El dashboard página por página

El archivo es `CongestionCOES.pbix`, con los datos incluidos. Tiene 9 páginas, una por bloque de la presentación; las pestañas llevan el número del hallazgo.

| Pestaña | Pregunta que responde | Lo que hay en pantalla |
| --- | --- | --- |
| 1. Exploración | ¿Dónde y cuándo se congestiona la red? | 5 KPIs, horas por mes, barras más congestionadas, MW nuevos, mapa de calor por hora. Filtros de año y corredor. |
| 2. Detalle por barra | ¿Cuánto del precio de una barra es congestión? | Selector de barra (empieza en Trujillo 220), 4 KPIs, línea mes a mes y tabla. |
| 3. Fallas y congestión | ¿Las fallas de las líneas grandes explican la congestión? (pregunta 4) | 3 KPIs, horas con congestión por mes y fallas en la red troncal por mes, en el mismo eje. |
| H1 · La U de la congestión | ¿Cuántas horas al año hubo congestión? | Horas por año e intensidad por corredor. |
| H2 · El costo del norte | ¿Quién paga la congestión? | Sobrecosto por zona y año; norte mes a mes 2025–2026. |
| H3 · La brecha de precios | ¿El precio se separa siempre o solo a ratos? | Promedio vs. mediana por año; brecha por mes. |
| H4 · Renovables vs. red | ¿Creció la red al ritmo de la generación? | MW nuevos por año y tipo; tabla de obras clave con fecha prevista y real. |
| H5 · El precio de referencia | ¿Cuánto costó la energía en Lima? | Costo marginal por año y por mes. |
| Cierre · Recomendación | ¿Qué hacer? | Mensaje, cifras clave y sobrecosto mensual del norte con 2026 en rojo. |

### Cómo leer una página de hallazgo

Las cinco páginas H tienen la misma estructura, para que nadie se pierda:

- **Arriba:** «HALLAZGO n DE 5» y un título que ya dice la conclusión.
- **Tres tarjetas:** las cifras que sostienen el hallazgo. La barra de color a la izquierda indica el tipo: **rojo = el problema** (norte, 2026, sobrecosto); gris oscuro = referencia.
- **Dos gráficos:** el principal arriba y el detalle abajo.
- **Panel derecho:** qué muestra, cómo leerlo, la cifra para recordar, cómo defenderlo y la limitación. Sirve para estudiar. En la presentación no se lee: la rúbrica penaliza la lectura. Se cuenta con palabras propias.

### Las 5 tarjetas de Exploración (todo el periodo, sin filtros)

| Tarjeta | Valor | Qué es |
| --- | --- | --- |
| Horas con congestión | 5 694 | Suma de 2020 a 2026 |
| Brecha de precios | 62 S/./MWh | Promedio del periodo |
| Costo marginal en Lima | 141 S/./MWh | Promedio del periodo |
| Fallas en la red troncal | 1 820 | Desconexiones y recierres en equipos de 220 kV o más |
| Pagado de más por el norte | S/ 365,6 M | Sobrecosto estimado del norte, suma 2020–2026 |

Ojo: el 141 de esta tarjeta es el precio promedio en Lima. Coincide por casualidad con la brecha promedio de 2026 (H3), que también es 141. Las tarjetas cambian al filtrar por año o corredor.

## Reparto entre los 5 integrantes

Cada integrante maneja sus pestañas del dashboard. La persona 1 abre con el contexto y la exploración. La persona 3 presenta el costo del norte y enseguida cómo leerlo (H5). La persona 4 presenta la brecha (H3) y descarta las fallas como causa (pestaña 3). La persona 5 presenta las obras que llegaron tarde (H4) y de ahí pasa a la recomendación. Los tiempos suponen 20 minutos de presentación más 3 minutos de reflexión del equipo; si tienen otro tiempo, escalen en proporción.

| Persona | Bloque | Pestañas | Min | Mensaje en una frase | Frase para pasar la palabra |
| --- | --- | --- | --- | --- | --- |
| 1 | Contexto + exploración | 1. Exploración y 2. Detalle por barra | 5,5 | La red no siempre puede llevar la energía barata adonde se necesita, y eso se ve en el precio. | «Veamos si este problema crece o se achica.» |
| 2 | H1 | H1 · La U de la congestión | 2,5 | La congestión bajó hasta 2022 y desde 2023 sube cada año, ahora en la red troncal. | «¿Y cuánto cuesta esto?» |
| 3 | H2 + H5 | H2 · El costo del norte, luego H5 · El precio de referencia | 4,5 | En 2026 la congestión le costó al norte unos S/ 298 millones, y no se explica solo porque la energía estuviera cara. | «¿El precio se separa siempre o solo a ratos?» |
| 4 | H3 + pregunta 4 | H3 · La brecha de precios, luego 3. Fallas y congestión | 3,5 | La brecha se disparó en 2026 por pocos episodios muy fuertes, y no fue por fallas: fue falta de capacidad. | «Si no son fallas, ¿por qué la red no da abasto?» |
| 5 | H4 + cierre | H4 · Renovables vs. red, luego Cierre · Recomendación | 4 | Las centrales llegaron antes que las líneas; por eso recomendamos acelerar la transmisión hacia el norte. | Preguntas del jurado |

**Orden de las pestañas.** Después del H2 se salta directo al H5, luego se vuelve al H3, de ahí a la pestaña 3 (fallas) y después al H4. El H5 va pegado al H2 porque explica cómo leer el sobrecosto en soles. Frase de la persona 3 para pasar de una a otra: «Antes de seguir, un cuidado al leer esta cifra.» La persona 4 pasa del H3 a las fallas con: «¿Será que la red falla mucho?». La persona 5 pasa del H4 al cierre con: «¿Qué recomendamos entonces?»

### Qué estudia cada persona

| Persona | Secciones de esta guía |
| --- | --- |
| Todos | El proyecto en 30 segundos, Cómo funciona la electricidad, La congestión y el costo marginal, Glosario, Preguntas generales, Cifras para memorizar, Limitaciones |
| 1 | Además: Los datos, El dashboard página por página, Guion de la persona 1 |
| 2 | Además: H1 |
| 3 | Además: H2 y H5 (y la sección "Quién paga") |
| 4 | Además: H3 y Pregunta 4 · Fallas y congestión |
| 5 | Además: H4, Cierre y recomendación, y Los 4 pasos del storytelling |

La reflexión del equipo (3 minutos) la preparan todos juntos.

### Guion de la persona 1 (contexto y exploración, 5,5 minutos)

1. **Apertura (1 min, lámina 1).** Empezar con la cifra, no con la agenda: «Este año, un problema que casi nadie ve le costó al norte unos 298 millones de soles.» Luego: «La electricidad viaja por líneas de transmisión, como autos por una carretera. Cuando la carretera se llena, la energía barata no llega y cada zona paga un precio distinto. Eso es la congestión, y quisimos medir cuánto le cuesta al Perú.»
2. **Contexto, datos y preguntas (2 min, láminas 2 a 7).** El esquema «centro barato, norte caro», el dataset, las dos partes del costo marginal, las 6 preguntas y la maqueta. Las láminas 6 y 7 son la maqueta que pide la rúbrica: señalar que cada caja dice qué pregunta responde.
3. **Exploración (2 min).** En la pestaña 1: las tarjetas, luego el gráfico de horas por mes («miren la U»), las barras más congestionadas y el mapa de calor por hora. Filtrar el año 2026 para que vean cómo cambian las tarjetas.
4. **Detalle (0,5 min).** En la pestaña 2, Trujillo 220 ya está elegida: «este es el precio del norte y esta línea, la parte que se debe a la congestión». Mostrar la lámina 9 (los cinco hallazgos) y pasar a H1.

Antes de presentar: abrir `CongestionCOES.pbix` (sin pulsar Actualizar) y dejar cada pestaña sin filtros extra. Practicar los clics al menos una vez.

## Los 5 hallazgos

Cada hallazgo tiene su pestaña, un guion de unos 2,5 minutos, la demo, las cifras y las preguntas probables. Regla de oro: **decir solo lo que muestran los datos y nombrar la limitación antes de que la pregunten.**

### H1 · La congestión dibuja una U (persona 2)

**Qué decir.** «En 2020 hubo 1 330 horas con congestión. Bajó a 324 en 2022 y desde 2023 sube cada año: 1 030 horas en 2026, de enero a noviembre. Pero no es la misma congestión: en 2020–2021 estaba en redes aisladas pequeñas; ahora está en las líneas grandes que abastecen a Lima y al norte.»

**Demo.**

1. Gráfico de arriba: señalar la forma de U y las columnas rojas de 2024–2026.
2. Gráfico de abajo (intensidad por corredor): la línea roja del norte pasa de casi cero a unos 29 S/./MWh en 2026.

**Cifras.**

| Año | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Horas con congestión | 1 330 | 1 130 | 324 | 373 | 697 | 812 | 1 030 |
| % del tiempo | 15,1 % | 12,9 % | 3,7 % | 4,3 % | 7,9 % | 9,3 % | 12,8 % |

Intensidad en el corredor norte: 0,1 S/./MWh en 2020 y 29,4 en 2026.

**Dónde está.** En 2020–2021, en zonas aisladas o regionales (Aguaytía, Alto La Luna). Desde 2024, en corredores troncales: Huanza y Planicie (abastecen a Lima), Ica y Punta Lomitas (costa sur-centro), La Niña 500 kV y Agrolmos (norte).

**Preguntas probables.**

- *¿Por qué bajó en 2022?* No lo analizamos y no queremos adivinar. Lo que sí muestran los datos es dónde está la subida reciente: en la red troncal, que es más cara para todos.
- *Si 2020 tuvo más horas que 2026, ¿no era peor antes?* En horas sí, pero eran redes pequeñas con poca demanda. Hoy son las líneas que abastecen a Lima y al norte, y por eso cuesta mucho más (H2).
- *¿El umbral de 1 S/./MWh no es arbitrario?* Es una convención. Con otro umbral cambian las horas, no la forma de U.

**Limitación.** Una media hora cuenta si *alguna* barra está congestionada, sea grande o pequeña.

### H2 · En 2026 la congestión le costó al norte unos S/ 298 millones (persona 3)

**Qué decir.** «Cuando la línea se llena, el norte paga más y el centro y el sur pagan menos. Estimamos que en 2026 la demanda del norte pagó unos S/ 298 millones de más por la congestión, 8,5 veces lo de 2025. Casi todo pasó en dos meses: mayo y junio sumaron S/ 224 millones, cuando se saturó el enlace Carabayllo–Chimbote de 500 kV y el MINEM dictó medidas temporales.»

**Demo.**

1. Gráfico de arriba: la barra roja del norte en 2026 frente a los años anteriores; señalar que centro y sur quedan bajo cero.
2. Gráfico de abajo: el pico de mayo y junio de 2026.

**Cifras (millones de soles, estimados).**

| Año | Norte | Centro | Sur |
| --- | --- | --- | --- |
| 2023 | 12,3 | −6,4 | 11,1 |
| 2024 | 16,0 | −23,7 | 35,7 |
| 2025 | 35,2 | −23,1 | −15,7 |
| 2026 (ene–nov) | **298,2** | −190,1 | −83,6 |

**Preguntas probables.**

- *¿Es una cifra oficial?* No. Es nuestra estimación: componente de congestión en Trujillo 220 kV, por mes y hora, × la energía que consumió el norte en ese mes y hora. Sirve para dimensionar el problema.
- *¿Por qué el centro y el sur salen negativos?* Porque su energía barata no pudo salir hacia el norte y abarató su precio local. Es la misma línea llena vista desde el otro lado.
- *¿Los tres números deberían sumar cero?* No. Son tres estimaciones separadas, cada una con su barra y su demanda; no es un balance contable.
- *¿Por qué Trujillo 220?* Es una barra principal de 220 kV del área norte y la usamos como termómetro de la zona. Con otra barra el monto sería distinto; no lo probamos con otras barras.

**Limitación.** Una sola barra por zona y una estimación propia.

### H3 · La brecha de precios se dispara por episodios extremos (persona 4)

**Qué decir.** «En cada media hora comparamos la barra más cara del país con la más barata. En 2026 la diferencia promedio fue 141 S/./MWh, 2,5 veces la de 2021–2024. Pero la mediana, el valor del medio, fue 46: no es récord. O sea, la mayor parte del tiempo los precios están cerca; el promedio sube por unos pocos episodios muy fuertes, como mayo y junio.»

**Demo.**

1. Gráfico de arriba: rojo = promedio, gris = mediana. En 2026 el rojo salta y el gris no.
2. Gráfico de abajo: los picos por mes son esos episodios.

**Cifras.**

- Brecha promedio: 141 S/./MWh en 2026, frente a 25–86 en 2021–2025.
- Promedio 2021–2024: 56,8 S/./MWh, así que 2026 es 2,5 veces.
- Mediana: 46 en 2026, frente a 73 en 2023.
- Caso extremo: en 2022–2023 un subsistema aislado de 60 kV en Nazca (Coracora, Llipata) llegó a cerca de 1 000 S/./MWh todo el mes.

**Preguntas probables.**

- *¿Por qué mostrar promedio y mediana?* Porque cuentan cosas distintas. El promedio dice cuánto cuesta en total; la mediana, qué pasa un día normal. Que se separen indica episodios extremos.
- *Si la mediana no es récord, ¿entonces no es grave?* Es grave porque el costo se concentra en esos episodios: mayo y junio solos le costaron al norte S/ 224 millones (H2).
- *¿Por qué la historia principal no se cuenta con la brecha?* Porque mezcla líneas grandes con redes locales pequeñas como Nazca. Por eso el mensaje central es el sobrecosto del norte.

**Limitación.** La brecha mezcla barras de 220–500 kV con redes locales.

### Pregunta 4 · Las fallas no explican el pico de 2026 (persona 4, después del H3)

**Qué decir (1 minuto).** «¿Será que la red falla mucho? Arriba están las horas con congestión por mes; abajo, las fallas en las líneas grandes en los mismos meses. Si las fallas causaran la congestión, subirían juntas. No pasa: en mayo y junio de 2026, el peor momento, hubo 27 fallas, frente a 95 en enero y febrero. La congestión de 2026 no viene de líneas averiadas, sino de líneas que no alcanzan.»

**Demo.** En la pestaña 3: señalar el pico rojo de mayo–junio arriba y las columnas bajas en esos meses abajo. Las tres tarjetas dan las cifras.

**Cifras.** 27 fallas en mayo–junio 2026; 95 en enero–febrero 2026; 355 horas con congestión en mayo–junio (más de un tercio de 2026). Correlación mensual entre fallas y horas con congestión: 0,02 (prácticamente cero).

**Preguntas probables.**

- *¿Qué es una falla en la red troncal?* Una desconexión o recierre de un equipo de 220 kV o más registrado por el COES.
- *¿Entonces las fallas nunca causan congestión?* Una falla puede causar congestión unas horas. Lo que mostramos es que el pico de 2026 no se explica por más fallas.
- *¿Por qué importa?* Porque cambia la solución: si fueran fallas, la respuesta sería mantenimiento; como es capacidad, la respuesta es construir transmisión.

**Limitación.** El cruce es mensual, no media hora a media hora.

### H4 · La generación renovable creció más rápido que la red (persona 5)

**Qué decir.** «Entre 2023 y 2026 entraron 1 548 MW de centrales eólicas y solares. Esa energía necesita líneas para llegar a las ciudades. Las líneas llegaron tarde: el enlace COYA de 500 kV operó unos 20 meses después de lo previsto, y las líneas de 500 kV hacia el norte, previstas para 2026, siguen en obra.»

**Demo.**

1. Gráfico de arriba: verde = eólica, amarillo = solar. Señalar el crecimiento de 2023 a 2025.
2. Tabla de abajo: obra por obra, la fecha prevista frente a la real.

**Cifras.**

| Año | Eólica (MW) | Solar (MW) |
| --- | --- | --- |
| 2023 | 296 | 0 |
| 2024 | 442 | 196 |
| 2025 | 0 | 457 |
| 2026 (ene–nov) | 0 | 157 |
| **Total** | **738** | **810** |

- 5 obras de 500 kV integradas en 2023–2026 (de 47 obras de transmisión en ese periodo).
- COYA (Mantaro–Nueva Yanango–Carapongo, 500 kV): contrato en enero de 2018 con 46 meses de plazo, o sea noviembre de 2021. Entró en operación comercial en julio de 2023.
- Líneas de 500 kV al norte (Huánuco–Tocache–Celendín–Trujillo y Celendín–Piura): aprobadas en el Plan de Transmisión 2020 para 2026; siguen en obra.

**Preguntas probables.**

- *¿Dicen que las renovables son el problema?* No. El problema es que la red no creció al mismo ritmo que la generación.
- *¿Demuestran que el retraso causó la congestión?* No demostramos causalidad. Mostramos que coinciden en el tiempo y en el lugar: el norte esperaba líneas para 2026 y en 2026 se disparó su congestión. Es una relación coherente, no una prueba.
- *¿De dónde salen las fechas previstas?* De contratos de concesión del MINEM y prensa especializada; están en `docs/fuentes.md` del repositorio.

**Limitación.** Solo tenemos fechas previstas para las obras clave.

### H5 · El precio de referencia cambia mucho de un año a otro (persona 3, después del H2)

**Qué decir.** «El sobrecosto se mide en soles. Si la energía está cara, el mismo problema físico cuesta más dinero. El precio en Lima fue 34 S/./MWh en 2020 y 273 en 2023, unas 8 veces más. Por eso comparamos 2026 con otro año caro: en 2023 el precio fue parecido, 273 frente a 259, y aun así el sobrecosto del norte pasó de 12 a 298 millones. El precio no lo explica todo: la congestión creció de verdad.»

**Demo.**

1. Gráfico de arriba: 2023 y 2026 son los años caros; 2026 en rojo.
2. Gráfico de abajo: los picos de precio de 2023 y de 2026.

**Cifras (como salen en el dashboard).**

| Año | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Costo marginal en Lima (S/./MWh) | 34 | 69 | 144 | 273 | 114 | 101 | 259 |

En `findings.md` algunos años salen 1 más (145, 274, 260): ahí se promedian todas las medias horas, y en el dashboard, los promedios mensuales. En la presentación usen las del dashboard.

**Preguntas probables.**

- *¿Por qué cambia tanto el precio?* No lo analizamos. **(contexto)** Influyen las lluvias y el caudal de los ríos (las hidroeléctricas), el precio del gas y los combustibles. En 2026 la prensa reportó una rotura del ducto de gas de TGP.
- *¿Entonces el sobrecosto de 2026 es solo porque la energía está cara?* No. Con un precio parecido al de 2023, el sobrecosto fue unas 24 veces mayor (298 frente a 12,3 millones), y las horas con congestión casi se triplicaron (373 frente a 1 030).

**Limitación.** No analizamos las causas del nivel de precios; es contexto, no una conclusión del proyecto.

## Cierre y recomendación (persona 5, después del H4)

La recomendación es **acelerar la transmisión hacia el norte**. Sale de juntar los cinco hallazgos: la congestión volvió (H1), en 2026 le costó al norte unos S/ 298 millones (H2), se concentra en episodios extremos (H3), coincide con líneas que llegaron tarde (H4) y no se explica solo por el precio de la energía (H5).

**Qué decir (1,5 minutos).** «En 2026 la congestión le costó a la demanda del norte unos S/ 298 millones, 8,5 veces más que en 2025; S/ 224 millones solo en mayo y junio. La red no siguió el ritmo de la generación nueva, y las líneas de 500 kV hacia el norte previstas para 2026 siguen en obra. Nuestra recomendación: acelerar la transmisión hacia el norte. Construir tarde también tiene un costo, y lo paga la demanda.»

**Demo.** En la pestaña Cierre, un solo gráfico: el sobrecosto mensual del norte desde 2020, con 2026 en rojo y la nota del pico de mayo–junio. No hace falta hacer clic: es la diapositiva final.

**Qué significa «acelerar» en concreto.** Es una propuesta del grupo a partir de los datos, no una conclusión técnica de ingeniería:

- Priorizar las líneas de 500 kV hacia el norte que ya están en el Plan de Transmisión.
- Publicar y seguir la fecha prevista frente a la real de cada obra, como hicimos con COYA.
- Medir la congestión cada mes con un tablero como este, para ver el costo de cada mes de retraso.

Si el jurado pregunta cuánto cuesta construir esas líneas: no lo estimamos. Lo que sí sabemos es cuánto costó no tenerlas en 2026.

## Los 4 pasos del storytelling (persona 5, en la lámina 10)

La rúbrica evalúa que los 4 primeros pasos del storytelling se vean en la presentación. La lámina 10 los muestra sobre la pestaña Cierre:

1. **Mensaje y acción.** El título dice la acción y la cifra: «Acelerar la transmisión hacia el norte», S/ 298 millones.
2. **Gráfico adecuado.** Columnas por mes: muestran el salto en el tiempo y el pico de mayo–junio de 2026.
3. **Eliminar el desorden.** Un solo gráfico, sin leyenda, cuadrícula tenue, años previos en gris.
4. **Capturar la atención.** Rojo solo para 2026, la anotación del pico y las cifras clave grandes en rojo.

Frase para cerrar el bloque: «Si alguien ve solo esta pantalla, en cinco segundos sabe qué pasó y qué proponemos.»

## La presentación (PPT)

El archivo es `Presentacion_Congestion_COES.pptx`. Cada lámina tiene notas para quien presenta.

| Lámina | Contenido | Quién |
| --- | --- | --- |
| 1 | Portada con la cifra de apertura (S/ 298 millones) | Persona 1 |
| 2 | La congestión en una imagen: centro barato, norte caro | Persona 1 |
| 3 | El dataset: cinco fuentes del COES | Persona 1 |
| 4 | Costo marginal = energía + congestión | Persona 1 |
| 5 | Las 6 preguntas y dónde se responden | Persona 1 |
| 6 y 7 | Maqueta del exploratorio, de los hallazgos y del aclaratorio | Persona 1 |
| 8 | Dashboard exploratorio (luego demo en Power BI) | Persona 1 |
| 9 | Los cinco hallazgos y la respuesta a la pregunta 4 | Persona 1 al pasar a H1 |
| (demo) | Pestañas H1, H2, H5, H3, 3. Fallas y H4 en Power BI | Personas 2 a 5 |
| 10 | Los 4 pasos del storytelling sobre la pestaña Cierre | Persona 5 |
| 11 | Recomendación: tres acciones | Persona 5 |
| 12 | Reflexión del equipo (3 minutos) | Todos |
| 13 | Gracias y preguntas | Todos |

## Reflexión del equipo (3 minutos, lámina 12)

Después de la presentación, la rúbrica pide unos 3 minutos sobre cómo trabajaron. Cada integrante debe poder explicar su aporte. Las tres preguntas:

1. **Un acuerdo clave o forma de coordinación que les funcionó.** Ejemplo del proyecto: un responsable por pestaña del dashboard, frases de transición acordadas y esta guía como glosario común.
2. **Una diferencia o dificultad y cómo la manejaron.** Ejemplo del proyecto: contar la historia con la brecha de precios o con el sobrecosto del norte. La brecha mezcla redes locales, así que se eligió el sobrecosto como mensaje y la brecha como apoyo. Otras decisiones reales: estimar el sobrecosto con una barra por zona, mostrar mediana además de promedio, y responder la pregunta 4 con un cruce mensual.
3. **Un aprendizaje de comunicación o liderazgo para próximos proyectos.** Ejemplo: separar hechos de interpretaciones y decir la limitación antes de que la pregunten.

**Importante:** los ejemplos de arriba salen de decisiones del análisis. Reemplácenlos o complétenlos con su experiencia real (quién propuso qué, cómo lo resolvieron, cómo se repartieron), y editen la lámina 12. Repartan las tres preguntas entre tres personas y que las otras dos agreguen una frase cada una.

## Preguntas generales del jurado

Cualquiera del grupo puede responderlas. Si nadie sabe una respuesta, se dice «no lo analizamos»: es mejor que inventar.

- **¿De dónde salen los datos y por qué confiar en ellos?** Del portal público del COES, el operador del sistema. Usamos los costos marginales revisados finales, la versión definitiva. Cualquiera puede repetir el análisis con los scripts del repositorio.
- **¿Por qué no está diciembre de 2026?** Porque el COES aún no publica su reporte final. Por eso 2026 dice «enero a noviembre».
- **¿La congestión es siempre mala?** **(contexto)** Un poco es normal: construir líneas para que nunca haya congestión sería carísimo. El problema es cuando crece como en 2026 y se concentra en una zona.
- **¿Qué relación hay con las fallas de la red?** Ninguna clara a nivel mensual (correlación 0,02): en el pico de mayo–junio de 2026 hubo pocas fallas. Ver la pestaña 3. No lo cruzamos media hora a media hora.
- **¿Esto le sube la luz a mi casa?** No directamente: el costo marginal es el precio entre empresas. **(contexto)** Con el tiempo influye en lo que pagan distribuidoras y grandes clientes.
- **¿Cómo hicieron el dashboard?** En Power BI, generado por un script que arma el modelo y las páginas. Así se puede reconstruir idéntico y revisar cada cambio.
- **¿Qué harían con más tiempo?** Tres cosas: cruzar fallas con congestión media hora a media hora, conseguir las fechas previstas de más obras y probar el sobrecosto con otras barras representativas.
- **¿Por qué un dashboard por hallazgo?** Para que cada pantalla responda una sola pregunta y quien presenta tenga a mano sus cifras y sus límites.

## Cifras para memorizar

Todos deberían saber estas once; cada presentador, además, las de su hallazgo.

| Cifra | Qué es | Hallazgo |
| --- | --- | --- |
| 1 030 horas | Congestión en 2026 (ene–nov), frente a 373 en 2023 | H1 |
| S/ 298 millones | Sobrecosto estimado del norte en 2026 | H2 |
| 8,5 veces | 2026 frente a 2025 (S/ 35 millones) | H2 |
| S/ 224 millones | Solo mayo y junio de 2026 | H2 |
| Carabayllo–Chimbote 500 kV | La línea que se saturó | H2 |
| 141 S/./MWh | Brecha promedio entre zonas en 2026; 2,5 veces la de 2021–2024 | H3 |
| 1 548 MW | Eólicos y solares nuevos en 2023–2026 | H4 |
| 20 meses | Retraso del enlace COYA 500 kV | H4 |
| 273 y 259 S/./MWh | Precio en Lima en 2023 y 2026, los dos años caros | H5 |
| 27 y 95 fallas | Fallas en la red troncal en may–jun y ene–feb de 2026 | Pregunta 4 |
| 266 barras · 83 meses | Tamaño de los datos de precios | Datos |

## Limitaciones (decirlas antes de que las pregunten)

- El sobrecosto es una **estimación propia** con una barra por zona, no una cifra oficial del COES.
- 2026 llega hasta noviembre: diciembre aún no tiene reporte final.
- Las fechas previstas de obras solo están para proyectos clave, sacadas de contratos y prensa.
- No analizamos las causas del nivel de precios (lluvias, gas, combustibles) ni el costo de construir las líneas.
- El cruce de fallas con congestión es mensual, no por media hora.
- En los datos de demanda faltan dos días de 2020, y 760 días tienen 47 de las 48 medias horas.

## Cómo abrir el dashboard

1. Instalar Power BI Desktop (gratis, solo Windows).
2. Abrir `CongestionCOES.pbix`. Los datos ya vienen dentro: no hace falta el repositorio, Python ni internet.
3. **No pulsar Actualizar.** El archivo buscaría los CSV en la carpeta de quien lo armó y daría error. Si alguien lo pulsa por accidente, basta con cerrar sin guardar y volver a abrir.
4. Antes de presentar, recorrer las 8 pestañas y quitar cualquier filtro que haya quedado puesto.

Para reconstruirlo desde los datos (solo si cambian), se usa el proyecto del repositorio: abrir `powerbi/CongestionCOES.pbip`, poner en el parámetro `RutaDatos` la ruta a `data\processed\` (Transformar datos > Editar parámetros) y pulsar Actualizar.

## Fuentes

- [COES – costos marginales revisados](https://www.coes.org.pe/Portal/mercadomayorista/costosmarginales/revisados)
- [COES – informe diario IEOD (demanda por zona)](https://www.coes.org.pe/Portal/PostOperacion/Reportes/Ieod)
- [COES – eventos relevantes](https://www.coes.org.pe/Portal/Eventos/Relevantes)
- [COES – integración de instalaciones de transmisión](https://www.coes.org.pe/Portal/Planificacion/NuevosProyectos/IntegracionInstalacion)
- [COES – operación comercial de unidades](https://www.coes.org.pe/Portal/Planificacion/NuevosProyectos/OperacionComercialUnidades)
- Reglamento del Mercado Mayorista (DS 026-2016-EM) y procedimiento PR-07 del COES: definen el costo marginal de energía y de congestión.
- Fechas previstas de obras: contratos del MINEM y prensa especializada; detalle en `docs/fuentes.md` del repositorio.
