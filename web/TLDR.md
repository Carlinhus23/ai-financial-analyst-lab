# TL;DR — `web/` (la web)

**En una frase:** las páginas que ves en el navegador; piden los datos al motor (`src/pipeline.py`) y solo se encargan de enseñarlos bonitos.

## Qué hay aquí

| Archivo o carpeta | En una línea |
| --- | --- |
| `views.py` | Las "vistas": una función por página que pide datos a `src/` y los prepara para la plantilla. |
| `templates/web/` | Las plantillas HTML: el esqueleto de cada página. |
| `context_processors.py` | **Lab:** da a TODAS las páginas la lista de empresas para el selector rápido del menú. |
| `apps.py` | Le dice a Django que esta carpeta es una app llamada `web`. |
| `models.py`, `admin.py`, `migrations/` | Vacíos a propósito: los datos financieros viven en DuckDB, no en la base de Django. |

## Las páginas

| Dirección | Vista | Plantilla | Qué enseña |
| --- | --- | --- | --- |
| `/` | `inicio` | `inicio.html` | Una tarjeta por empresa (precio, PER, crecimiento), agrupadas por sector. |
| `/empresa/AAPL/` | `empresa` | `empresa.html` | Precio, capitalización y PER en grande; ratios por bloques con minigráfico, fórmula al pasar el ratón y mediana del sector; estados financieros; enlace a los 10-K; botón de IA. |
| `/empresa/AAPL/csv/` | `empresa_csv` | — | Descarga los ratios en un CSV que Excel abre bien. |
| `/comparar/` | `comparar` | `comparar.html` | El último año de todas las empresas, con mediana por sector y orden por cualquier ratio. |
| `/comparar/csv/` | `comparar_csv` | — | **Lab:** la tabla de Comparar en CSV (una fila por empresa, sin medianas). |
| `/comparar/ia/?a=AAPL&b=MSFT` | `comparar_ia` | `comparar_ia.html` | La IA compara dos empresas; `&nueva=1` (botón "Pedir otra comparación") ignora la guardada. |
| `/metodologia/` | `metodologia` | `metodologia.html` | Todas las fórmulas, las fuentes y las reglas. |
| `/calidad/` | `calidad` | `calidad.html` | Cada "—" de la web y su motivo. |

Inicio, empresa y comparar existen también en el principal (más sencillas); las demás son solo del lab.

`base.html` es el marco común (menú con la página actual marcada, selector de empresa, estilos de Pico.css más CSS propio, y pie): las demás plantillas lo "heredan" y solo rellenan su parte.

## La regla

Las vistas no calculan nada: solo piden a `src/` y formatean (con `src/formato.py`). Si una cifra está mal, el fallo está en `src/`, no aquí. Lo único "de dibujo" es `_minigrafico`, que reescala cifras ya calculadas para pintar la línea.

Colores: verde/rojo **solo** para el signo de las variaciones (crecimiento). Un ratio normal no se colorea, porque si es bueno o malo depende del sector.
