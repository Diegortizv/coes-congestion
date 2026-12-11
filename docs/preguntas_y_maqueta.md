# El precio de no construir a tiempo: preguntas del negocio y maqueta

**Mensaje central:** la red de transmisión no siguió el ritmo de la generación nueva y en 2026 la congestión le costó a la demanda del norte unos S/ 298 millones (estimado, enero a noviembre).

**Acción propuesta:** acelerar la transmisión hacia el norte (líneas de 500 kV del Plan de Transmisión).

## Preguntas del negocio y dónde se responden

La rúbrica pide que cada gráfico responda una pregunta y que cada pregunta tenga al menos un visual. Esta tabla es el mapa.

| # | Pregunta | Visual que la responde | Página |
|---|---|---|---|
| 1 | ¿Cuánto ha crecido la congestión entre 2020 y 2026? | Tarjeta "Horas con congestión"; columnas de horas por mes; horas por año | 1. Exploración · H1 |
| 2 | ¿En qué barras y corredores se concentra? | Barras horizontales de barras clave (color = corredor); intensidad por corredor; selector y tabla por barra | 1. Exploración · 2. Detalle por barra · H1 |
| 3 | ¿Cuánto encarece la congestión la energía para cada zona? | Tarjetas "Brecha de precios", "Costo marginal en Lima" y "Pagado de más por el norte"; sobrecosto por zona y año; brecha promedio vs. mediana; costo marginal de referencia | 1. Exploración · H2 · H3 · H5 · Cierre |
| 4 | ¿Se relaciona la congestión con las fallas en la red troncal? | Tarjeta "Fallas en la red troncal"; columnas de horas con congestión y de fallas por mes, en el mismo eje | 1. Exploración · 3. Fallas y congestión |
| 5 | ¿Qué pasó con la generación nueva y las obras de transmisión? | Columnas apiladas de MW nuevos por año y tipo; tabla de obras clave con fecha prevista y real | 1. Exploración · H4 |
| 6 | ¿En qué meses y horas aparece la congestión? | Columnas de horas por mes; mapa de calor barra × hora del día; brecha por mes | 1. Exploración · H3 |

**Respuesta a la pregunta 4.** Mes a mes, la correlación entre fallas en la red troncal y horas con congestión es 0,02. En mayo–junio de 2026, el pico de congestión (355 horas), hubo 27 fallas, frente a 95 en enero–febrero. La congestión de 2026 es un problema de capacidad, no de fallas. Limitación: el cruce es mensual, no por media hora.

## Maqueta del dashboard exploratorio

![Maqueta del dashboard exploratorio: cada visual lleva la pregunta que responde](img/maqueta_exploratorio.png)

Las maquetas se dibujan con matplotlib (`scripts/build_maquetas.py`). Las formas de los gráficos son ilustrativas: una maqueta se hace antes de tener los datos.

- Encabezado con la pregunta "¿Dónde y cuándo se congestiona la red?" y filtros de año y corredor en una fila.
- Fila de 5 tarjetas: horas con congestión (P1), brecha de precios (P3), costo marginal en Lima (P3), fallas en la red troncal (P4), pagado de más por el norte (P3, en rojo).
- Centro: horas por mes con 2025–2026 en rojo (P1, P6) y barras clave más congestionadas (P2).
- Abajo: MW nuevos por año y tipo (P5) y mapa de calor por hora (P6).
- Páginas de apoyo: 2. Detalle por barra (P2) y 3. Fallas y congestión (P4).

## Maqueta de las páginas de hallazgo (H1 a H5)

![Maqueta de una página de hallazgo](img/maqueta_hallazgo.png)

Misma estructura en todas: título que ya dice la conclusión, tres tarjetas con las cifras, un gráfico principal que responde la pregunta, un gráfico de detalle (cuándo o dónde) y un panel guía con qué muestra, cómo leerlo, la cifra, cómo defenderlo y la limitación.

## Dashboard aclaratorio (storytelling): los 4 pasos

![Maqueta del dashboard aclaratorio con los 4 pasos numerados](img/maqueta_aclaratorio.png)

| Paso | Cómo se aplica en la página Cierre |
|---|---|
| 1. Mensaje y acción | El título dice la acción y la cifra: "Acelerar la transmisión hacia el norte: en 2026 la congestión le costó a la demanda del norte S/ 298 millones". |
| 2. Gráfico adecuado | Columnas del sobrecosto mensual del norte desde 2020: muestran el salto en el tiempo y el pico de mayo–junio de 2026. |
| 3. Eliminar el desorden | Un solo gráfico, sin leyenda, cuadrícula tenue, años previos en gris. |
| 4. Capturar la atención | Rojo solo para 2026, anotación del pico (Carabayllo–Chimbote 500 kV) y cifras clave grandes en rojo. |
