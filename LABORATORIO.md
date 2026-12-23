# Laboratorio: reglas del loop

Pedido por Carlos el 07-11-2026. Cuando diga "empieza el loop", se programa una
tarea cada 5 minutos (`CronCreate`, `*/5 * * * *`) con el texto:
"Vuelta del loop del laboratorio: sigue LABORATORIO.md". Cuando diga "termina el
loop" (o "para"), se borra con `CronDelete`. Las tareas solo viven mientras dure
la sesión de Claude Code y caducan a los 7 días.

## Cada vuelta (UNA sola mejora, nunca dos)

1. Si la vuelta anterior no ha terminado, no empezar otra.
2. `git pull` en esta carpeta. Comprobar que `pytest` pasa antes de tocar nada.
3. Elegir la primera idea de la cola que no esté hecha. Si una idea pide una
   dependencia nueva, mover archivos o cambiar la arquitectura, saltarla y
   dejarla anotada para preguntar a Carlos.
4. Hacerla con el MÍNIMO código, siguiendo `CLAUDE.md` (el LLM no calcula,
   `src/` no importa Django, tests sin internet, nunca leer `.env`).
5. Tests nuevos para lo nuevo. `pytest` y `ruff check .` limpios. Si algo
   falla y no se arregla en esa vuelta: `git restore .` y anotar el motivo.
5b. (23-12-2026) Actualizar el `TLDR.md` de cada carpeta tocada (y el de la
   raíz si cambia una página o un archivo suelto), marcando "Lab:" lo nuevo.
   Van en el mismo commit que la mejora.
6. `.\fin.ps1 "<mensaje en inglés>"`: un commit por mejora, subido al lab.
7. Guía de estudio, pestaña "Laboratorio (mejoras propuestas)": añadir una fila
   a la tabla de mejoras y una sección `### N. <nombre>` al final con:
   qué hace · por qué te conviene (venderla, para la demo y el TFG) ·
   dificultad para Carlos (x/5 y por qué, según la escala de la pestaña) ·
   archivos tocados · cómo verlo · commit (para `git cherry-pick`) ·
   de qué mejoras anteriores depende.
   Si la conexión con Claude Docs no está (pasó el 23-12-2026), escribir esa
   fila y esa sección en `GUIA_PENDIENTE.md` (mismo formato) y pasarlas a la
   guía en cuanto vuelva; luego vaciar el archivo.
8. Mover la idea a "Hechas" abajo, con el hash del commit.
9. Contar a Carlos en 3-4 líneas qué se ha hecho y la frase de venta.

## Pasar una mejora al principal (solo si Carlos lo pide)

En la carpeta principal: `git fetch lab` (remoto
`https://github.com/Carlinhus23/ai-financial-analyst-lab.git`; añadirlo si
falta) y `git cherry-pick <hash>`. Luego tests, ruff, actualizar las DOS
pestañas de la guía y poner la decisión "Ya en el principal".

## Ids de la guía de estudio

- Doc: `77b85f5f-732c-4545-bb96-3da49f64569d`
- Pestaña Laboratorio: archivo `8489c591-5a02`, cuerpo `beca36f9-3a67`
- Enum "Decisión": `d9c92ff1-995e` (0 Pendiente de decidir, 1 Pasar al
  principal, 2 Descartar, 3 Ya en el principal)
- Leer con `sinceRev` antes de editar: Carlos puede haber cambiado la tabla.

## Cola de interfaz (PRIORIDAD: Carlos pidió "mejora la interfaz", 07-11-2026)

Sin dependencias nuevas: Pico.css (ya está) + CSS propio en `base.html`.
Nada de colores que juzguen "bueno/malo" un ratio (depende del sector).

I1. Portada con tarjetas por empresa (nombre, precio, PER, crecimiento de
    ventas), agrupadas por sector.
I2. Tabla de ratios de la empresa agrupada en bloques (endeudamiento y
    liquidez, rentabilidad, eficiencia, caja, crecimiento).
I3. Fórmula de cada ratio al pasar el ratón por su nombre.
I4. Cabecera de empresa con cifras destacadas grandes (precio,
    capitalización, PER).
I5. Verde/rojo solo para el SIGNO de variaciones (sesión, crecimiento).
I6. Comparar: cabecera y primera columna fijas al desplazarse.
I7. Botón "Explicar con IA" con indicador de espera (aria-busy de Pico).
I8. Navegación: página actual marcada y selector rápido de empresa.

## Cola de ideas (por orden; las primeras, las más vistosas para la demo)

1. Verificador de cifras de la IA: avisar si la explicación trae un número
   que no está en la ficha.
2. Crecimiento interanual de ventas y beneficio neto en la página de empresa.
3. Gráfico de la evolución de los ratios en la página de empresa (Chart.js por
   CDN, como Pico.css).
4. Mostrar los estados financieros (balance, resultados y flujos) de la empresa.
5. Mediana del sector en `/comparar/` (contexto sin umbrales arbitrarios).
6. Enlace a cada 10-K original en la SEC (trazabilidad de la fuente).
7. Ordenar la tabla de `/comparar/` pulsando en la cabecera.
8. Descargar los ratios de una empresa en CSV.
9. Rotación de activos y días de inventario (ratios nuevos con tests).
10. Guardar la última explicación de la IA para no repetir la llamada.
11. Cobertura de intereses con `InterestExpense` de la SEC (si hay dato fiable).
12. Explicación de la IA comparando dos empresas.

## Hechas

- Idea 1 · Verificador de cifras de la IA · `76bf119` · 2/5 (07-11-2026).
- Idea 2 · Crecimiento interanual de ventas y beneficio · `ac59c3d` · 2/5
  (07-11-2026).
- Idea 3 · Minigráficos SVG de evolución (sin Chart.js: sería dependencia
  nueva; si Carlos quiere gráficos grandes, preguntarle) · `2531b5d` · 3/5
  (07-11-2026).
- Idea 4 · Estados financieros (desplegable, millones) · `a61ac9e` · 1/5
  (07-11-2026).
- Idea 5 · Mediana del sector en Comparar · `090bf46` · 2/5 (07-11-2026).
- Idea 6 · Enlace a la lista de 10-K de la empresa en la SEC · `da222e5` · 1/5
  (07-11-2026). Pendiente (preguntar a Carlos): enlace al 10-K de cada año,
  guardando el `accn` en una columna nueva (hay que regenerar la base).

- Idea 7 · Ordenar Comparar por un ratio, dentro de cada sector · `b257cd6` ·
  2/5 (07-11-2026). Depende de la 5.

- Idea 8 · Descargar los ratios en CSV para Excel · `9f94319` · 2/5
  (07-11-2026).

- Idea 9 · Rotación de activos y días de inventario · `c1bb35f` · 1/5
  (07-11-2026).

- Idea 10 · Guardar explicaciones de la IA en DuckDB (tabla ai_explanation,
  clave = ficha exacta) · `754aab2` · 3/5 (07-11-2026). Depende de la 1.
  Posible mejora: botón "pedir otra explicación".

- I1 · Portada con tarjetas (guía: mejora 11) · `fef633e` · 2/5 (07-11-2026).
  Depende de la 2.
- I2 · Ratios agrupados en bloques (guía: mejora 12, `GRUPOS_RATIOS`) ·
  `1c0e5cf` · 1/5 (07-11-2026). Depende de 2, 3 y 9.
- I3 · Fórmula al pasar el ratón (guía: mejora 13, `FORMULAS_RATIOS`) ·
  `3d9b5eb` · 1/5 (07-11-2026). Depende de la 12.
- I4 · Precio, capitalización y PER en grande (guía: mejora 14) · `959d2c6` ·
  1/5 (07-11-2026).
- I5 · Verde/rojo solo para variaciones (guía: mejora 15,
  `COLUMNAS_CON_SIGNO`) · `765ba58` · 2/5 (07-11-2026). Depende de 2, 11, 12, 14.
- I6 · Cabecera y columna fijas en Comparar (guía: mejora 16, `.tabla-fija`)
  · `50ce03d` · 2/5 (07-11-2026).
- I7 · Indicador de espera en el botón de IA (guía: mejora 17, primer
  JavaScript: un onclick con aria-busy) · `518c5df` · 2/5 (07-11-2026).

Loop cada 3 min (Carlos, 07-11-2026), prioridad a la interfaz.
- I4b · Arreglo de la 14: cifras sin partir (nowrap + columnas de 16rem;
  guía: sección 14b) · `4387832` (07-11-2026). Va con `959d2c6`.

- I8 · Página actual marcada y selector de empresa (guía: mejora 18; context
  processor `web/context_processors.py`) · `dea244e` · 3/5 (07-11-2026).
  Depende de la 7.

Cola de interfaz ampliada (07-11-2026):
I9. Página "Metodología": todas las fórmulas (FORMULAS_RATIOS), fuentes y
    decisiones (LLM no calcula, sin umbrales, NaN...). Enlace en el menú.
    También resuelve que el title de las fórmulas no se ve en el móvil.
I10. Comprobar de verdad la vista de móvil (ver pendiente de abajo).
Después, volver a la cola de ideas (11 y 12).

- I9 · Página de Metodología (guía: mejora 19) · `2f81108` · 1/5
  (07-11-2026). Su texto menciona las mejoras 1, 5, 13 y 15: si pasa al
  principal sin ellas, quitar esas frases.

- I10 · Arreglos para el móvil: menú que baja de línea y cifras sin partir
  (guía: mejora 20) · `cc3df8f` · 1/5 (07-11-2026). Depende de 18 y 19.
  Cómo mirar el móvil: Edge sin ventana no baja de ~500 px y Django bloquea
  los iframes (X-Frame-Options, bien). Guardar copias con curl en el
  scratchpad y verlas en `movil.html` (3 iframes de 390x844) con
  `--allow-file-access-from-files`.

COLA DE INTERFAZ TERMINADA.
- Idea 11 · Cobertura de intereses: NO HECHA (07-11-2026). En la SEC: AAPL
  deja de dar intereses en 2023, GE sin dato reciente, y JNJ/XOM/GE/PFE sin
  resultado operativo -> solo 7 de 12 bien. Además pide columna nueva y
  regenerar la base. Preguntar a Carlos.
- Idea 12 · La IA compara dos empresas (guía: mejora 21;
  `INSTRUCCIONES_COMPARAR`, `comparar_empresas`, `_explicar_con_memoria`,
  `/comparar/ia/`) · `949118f` · 3/5 (07-11-2026). Depende de 1, 10, 17, 18.

Cola nueva (07-11-2026), sin dependencias ni cambios en la base:
13. Página de empresa: columna "Mediana del sector" (último año) junto a los
    ratios, reutilizando calcular_medianas_sector.
14. Botón "Pedir otra explicación" (ignorar la guardada y guardar la nueva).
15. Página "Calidad de datos": qué ratios salen "—" en cada empresa y por qué
    (falta el dato en la SEC, patrimonio negativo...).
- Idea 13 · Mediana del sector en la página de empresa (guía: mejora 22) ·
  `73d8ccc` · 2/5 (07-11-2026). Depende de 5 y 12.
- Idea 14 · Botón "Pedir otra explicación" (guía: mejora 23; `nueva=True`,
  `?explicar=nueva`) · `e289400` · 2/5 (07-11-2026). Depende de 10, 17, 21.
- Idea 15 · Página de Calidad de datos (guía: mejora 24;
  `src/financial/calidad.py`, `/calidad/`) · `94cdbe6` · 3/5 (07-11-2026).
  Depende de 2, 9 y 19.

Cola nueva (07-11-2026), pequeñas y sin tocar la base:
16. "Pedir otra explicación" también en la comparación de dos empresas.
17. Instrucciones de la IA: no usar "superior/inferior/mejor/peor", solo
    "mayor/menor" (visto en la mejora 21).
18. Descargar la tabla de Comparar en CSV (como la mejora 8).
19. Test que abre todas las páginas de la web y comprueba que dan 200.
Loop parado por Carlos el 07-11-2026 tras la idea 15 (la 16 no se empezó).

- TLDR por carpeta (23-12-2026, pedido por Carlos): un `TLDR.md` en cada
  carpeta, explicado "para alguien de 17 años", adaptado al lab (marca
  "Lab:" lo que no está en el principal) · `9aa6b5d` · 1/5. Guía: mejora 25 (en
  `GUIA_PENDIENTE.md` hasta que vuelva Claude Docs).
Loop reanudado el 23-12-2026 (Claude Docs vuelve: mejora 25 ya en la guía).
- Idea 16 · "Pedir otra comparación" (guía: mejora 26; `comparar_empresas(...,
  nueva)`, `&nueva=1`) · `77bf05f` · 1/5 (23-12-2026). Depende de 10, 17, 21, 23.
- Idea 17 · La IA compara con "mayor/menor", nunca "mejor/peor" (guía: mejora
  27) · `7e33ed6` · 1/5 (23-12-2026). Probada con Gemini (AAPL/MSFT, KO/PEP).
  Para llamar a Gemini desde un script por stdin: `load_dotenv(".env")`.
- Idea 18 · CSV de la tabla de Comparar (guía: mejora 28; `comparar_csv`,
  `_respuesta_csv` compartida con la 8) · `288279a` · 2/5 (23-12-2026).
  Depende de la 8.
- Idea 19 · Test que abre todas las páginas (guía: mejora 29;
  `test_todas_las_paginas_responden`, recorre `get_resolver()`) · `2cdf003` ·
  2/5 (23-12-2026).
COLA 16-19 TERMINADA. Cola nueva (23-12-2026), pequeñas y sin tocar la base:
20. Página de empresa: enlace "Comparar con…" que abre /comparar/ia/ con esta
    empresa ya elegida (selector de la otra).
21. Inicio: fecha de la última actualización de los datos (máx. de la columna
    de descarga), para que se vea que los datos son recientes.
22. Comparar: resaltar la fila de la empresa al llegar desde su página
    (/comparar/#AAPL con :target en CSS).
23. Página de empresa: "año fiscal 2025 = de oct-2024 a sep-2025" (fecha de
    cierre de cada ejercicio, que ya está en la base) bajo la tabla.
Loop parado por Carlos el 23-12-2026 tras la idea 19 (la 20 no se empezó).
Siguiente: idea 20. Ojo: en PowerShell, no usar `2>&1` con fin.ps1 (los avisos
de git salen como error aunque el commit y el push funcionen).
Para probar algo que solo se ve al desplazarse: copiar la página con curl al
scratchpad, añadir un <script> que haga scrollTop/scrollLeft, y capturar con
--virtual-time-budget=3000 (las anclas #X en Edge sin ventana no son fiables).
En mejoras visuales, MIRARLAS: reiniciar la web (con --noreload no recarga
plantillas) y captura con Edge sin ventana:
`msedge --headless=new --disable-gpu --hide-scrollbars --window-size=1280,1000
--screenshot=<scratchpad>\x.png http://127.0.0.1:8001/...`, luego leer la imagen.
Web del lab para Carlos: `runserver 8001 --noreload` en segundo plano (el
recargador automático no detectó cambios): reiniciarla tras cada mejora.

Guía: tabla de mejoras `mrvek3gz8sk.80432` (cambia de id si se reescribe). Filas: insert `as: blocks` con `side: end` sobre la tabla.
Ejemplos con cifras en la guía: sacarlas SIEMPRE de los datos reales.
Para añadir una fila, LEER antes la tabla (`view` + `parentId`): si Carlos ha
cambiado alguna Decisión, conservarla (mismo `index` en su dropdown). Secciones
`### N.` al final de la pestaña (insert en root, end). Última rev: 49.
