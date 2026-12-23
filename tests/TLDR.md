# TL;DR — `tests/` (las pruebas automáticas)

**En una frase:** pruebas que comprueban solas que cada parte del programa hace lo que debe; se ejecutan con `pytest` y ninguna usa internet ni tu base de datos real.

## Qué hay aquí

Cada archivo prueba el archivo de `src/` o `web/` con el mismo nombre:

| Archivo | Qué comprueba |
| --- | --- |
| `test_sec_client.py`, `test_yahoo_client.py` | Que se traducen bien los datos de la SEC y de Yahoo (con respuestas falsas, sin internet). |
| `test_transformer.py`, `test_validator.py` | Que las tablas se ordenan bien y que los datos malos se rechazan. |
| `test_duckdb_manager.py` | Guardar y leer en una base temporal que se borra al acabar (también las explicaciones guardadas). |
| `test_ratios.py` | Cada fórmula con números conocidos, cuyo resultado se sabe de antemano. |
| `test_calidad.py` | **Lab:** que cada "—" lleva el motivo correcto. |
| `test_explicador.py` | La conexión con Gemini, con un Gemini falso. |
| `test_verificador.py` | **Lab:** que se detectan las cifras que la IA se inventa. |
| `test_pipeline.py` | Que el director de orquesta llama a todo en orden. |
| `test_web.py` | Que cada página carga y enseña lo que debe. **Lab:** `test_todas_las_paginas_responden` abre todas las direcciones de `config/urls.py`, también las que se añadan en el futuro. |
| `conftest.py` | Datos falsos compartidos (una "Apple" inventada) que usan los demás tests. |

En el lab hay 155 tests (en el principal, 94).

## Cómo se leen

Casi todos siguen el mismo esquema: **preparar** datos → **ejecutar** la función → **comprobar** el resultado con `assert`. El nombre de cada test dice en español lo que prueba.

## Para tener en cuenta

`inicio.ps1` y `fin.ps1` los ejecutan solos: si alguno falla, `fin.ps1` no sube nada a GitHub.
