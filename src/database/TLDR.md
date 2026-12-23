# TL;DR — `src/database/` (guardar los datos)

**En una frase:** guarda las tablas en un archivo de base de datos (DuckDB) y las devuelve cuando se piden, para no tener que descargarlo todo cada vez.

## Qué hay aquí

| Archivo | En una línea |
| --- | --- |
| `duckdb_manager.py` | Todas las operaciones con la base: guardar un estado, leerlo, listar empresas, unir los tres estados y (en el lab) guardar las explicaciones de la IA. |

## Las funciones clave

- `guardar_estado(df, tabla)`: guarda una tabla. Si ya había datos de esa empresa y ese año, los sustituye; el resto lo deja como estaba.
- `obtener_estado(tabla, symbols)`: lee lo guardado de una o varias empresas.
- `obtener_datos_analisis(symbols)`: une balance, cuenta de resultados y flujos de caja con un `INNER JOIN` (SQL) por empresa y fecha. De aquí salen los datos para los ratios.
- `obtener_empresas()`: qué empresas tienen datos guardados.

## Solo en el lab: la "memoria" de la IA

- `guardar_explicacion` / `obtener_explicacion`: guardan y recuperan lo que escribió Gemini en la tabla `ai_explanation`.
- La clave es **la ficha exacta**: si cambia una sola cifra (por ejemplo, el PER con el precio de otro día), es otra ficha y se pide otra explicación.
- Ventajas: sale al instante, no gasta llamadas y funciona aunque Gemini esté saturado.

## Para tener en cuenta

- Solo acepta nombres de tabla de una lista (`TABLAS_PERMITIDAS`): así nunca se mete texto raro en una consulta SQL.
- El archivo `ai_financial_analyst.duckdb` no se sube a GitHub: se crea con `python main.py`.
- DuckDB no deja que dos programas escriban a la vez: no ejecutes `main.py` con la web encendida.
