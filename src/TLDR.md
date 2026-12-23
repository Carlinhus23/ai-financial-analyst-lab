# TL;DR — `src/` (el motor)

**En una frase:** aquí está todo lo que hace el programa de verdad (descargar, guardar, calcular y explicar), escrito en Python puro para que funcione y se pruebe sin necesidad de la web.

## Qué hay aquí

| Carpeta o archivo | En una línea |
| --- | --- |
| `data/` | Trae los datos de internet (SEC y Yahoo), los pone en tablas y comprueba que cuadran. |
| `database/` | Guarda los datos (y, en el lab, las explicaciones de la IA) en DuckDB y los vuelve a leer. |
| `financial/` | Las fórmulas de los ratios y, en el lab, el porqué de cada "—" (`calidad.py`). |
| `llm/` | La conexión con Gemini y, en el lab, el verificador de sus cifras. |
| `pipeline.py` | El "director de orquesta": llama a los demás en el orden correcto. |
| `formato.py` | Convierte números en texto bonito: 0.25 → "25,0 %", 1.5 → "1,50". |

## Lo que `pipeline.py` sabe hacer

| Función | Qué hace |
| --- | --- |
| `actualizar_empresa` | Descarga, valida y guarda una empresa (lo usa `main.py`). |
| `obtener_ratios`, `obtener_perfil`, `obtener_comparacion`, `listar_empresas` | Leen de la base y calculan; no llaman a internet. |
| `ficha_empresa` | El texto con todas las cifras que se le da a la IA. |
| `explicar_empresa` | La IA explica una empresa (con `nueva=True`, pide otra explicación). |
| `comparar_empresas` | **Lab:** la IA compara dos empresas con sus dos fichas (con `nueva=True`, pide otra comparación). |
| `obtener_calidad` | **Lab:** qué ratios salen "—" y por qué. |

En el lab, las dos de la IA pasan por `_explicar_con_memoria`: si esa misma ficha ya se explicó, devuelve la guardada al instante; si no, llama a Gemini y la guarda. Y siempre pasa el verificador.

## La regla

Nada de `src/` importa Django. Así el motor se puede probar solo, y la web se podría cambiar por otra sin tocarlo.
