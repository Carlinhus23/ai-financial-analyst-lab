# TL;DR — el proyecto entero (versión LABORATORIO)

**En una frase:** la misma idea que el proyecto principal (descargar las cuentas oficiales de 12 grandes empresas de EE. UU., calcular sus ratios con Python y enseñarlos en una web donde Gemini los explica sin inventarse números), pero con mejoras experimentales que tú decides si pasan al principal.

> Esto es el **laboratorio**: una copia aparte (`Desktop\AI FINANCIAL ANALYST LAB`). Lo que se hace aquí no toca tu TFG hasta que tú lo pidas.

## El camino de los datos (de izquierda a derecha)

SEC + Yahoo → `src/data/` (descargar, ordenar, revisar) → `src/database/` (guardar) → `src/financial/` (calcular ratios) → `src/llm/` (la IA explica y se comprueba) → `web/` (lo que ves en el navegador)

## Qué hay en cada carpeta

| Carpeta | En una línea |
| --- | --- |
| `src/` | El "motor": todo el trabajo de verdad, en Python puro, sin web. |
| `web/` | La web (Django): páginas que piden datos al motor y los enseñan bonitos. |
| `config/` | Los ajustes de Django: qué apps hay, dónde está la base, qué direcciones existen. |
| `tests/` | Pruebas automáticas que comprueban que todo funciona (ninguna usa internet). |
| `docs/` | Por qué se tomó cada decisión importante. |
| `learning/` | Mis primeros scripts de práctica. Histórico: no forman parte del programa. |

## Los archivos sueltos de aquí

- `LABORATORIO.md`: **solo existe en el lab.** Las reglas del loop de mejoras, la cola de ideas y la lista de mejoras hechas con su commit. `GUIA_PENDIENTE.md` guarda lo que falta pasar a la guía de estudio mientras no hay conexión con ella.
- `main.py`: el botón de "actualizar todo". Descarga las 12 empresas, las guarda y enseña sus ratios en la terminal.
- `manage.py`: el mando de Django. Con `python manage.py runserver` se enciende la web.
- `inicio.ps1` / `fin.ps1`: al empezar (trae lo último de GitHub y pasa los tests) y al terminar (tests, revisión y subida a GitHub).
- `requirements.txt`: la lista de librerías que hay que instalar (las mismas que en el principal: el lab no añade ninguna).
- `pyproject.toml`: ajustes de pytest (tests) y ruff (revisor de estilo).
- `.env.example`: qué claves secretas hacen falta (solo los nombres; las de verdad van en `.env`, que no se sube).
- `README.md`: presentación del proyecto. `CLAUDE.md`: notas para que Claude sepa cómo trabajar contigo.
- `TLDR.md` (este) y uno en cada carpeta: resúmenes rápidos de qué hay dentro.

## Cómo pasar una mejora al principal

Cada mejora es un commit. Si te gusta una, se copia al principal con `git cherry-pick <commit>` (Claude lo hace si se lo pides).

## La regla de oro

La IA **nunca calcula**. Todas las cifras salen de fórmulas en Python con tests; la IA solo las explica. En el lab, además, un verificador avisa si la IA escribe un número que no estaba en la ficha.
