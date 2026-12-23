# TL;DR — `config/` (los ajustes de Django)

**En una frase:** la configuración general de la web: qué apps tiene, dónde está la base de datos y qué dirección lleva a cada página.

## Qué hay aquí

| Archivo | En una línea |
| --- | --- |
| `settings.py` | Los ajustes: lee `DJANGO_SECRET_KEY` de `.env`, activa la app `web`, dice dónde está la base de datos (`RUTA_DUCKDB`) y (lab) registra `web.context_processors.menu`, que da el selector de empresas a todas las páginas. |
| `urls.py` | El "índice" de direcciones: `/` inicio, `/empresa/<ticker>/` empresa, `/empresa/<ticker>/csv/` descarga CSV, `/comparar/` comparar, `/comparar/csv/` su CSV (lab), `/comparar/ia/` la IA compara dos, `/metodologia/` y `/calidad/`. |
| `wsgi.py`, `asgi.py` | Para publicar la web en un servidor de verdad. Los creó Django y de momento no se tocan. |
| `__init__.py` | Vacío: solo le dice a Python que esta carpeta es un paquete. |

## Para tener en cuenta

- Sin `DJANGO_SECRET_KEY` en tu `.env`, Django no arranca (ni los tests).
- Para añadir una página nueva hay dos pasos: una vista en `web/views.py` y una línea en `urls.py`.
