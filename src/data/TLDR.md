# TL;DR — `src/data/` (traer y revisar los datos)

**En una frase:** descarga las cuentas de cada empresa, las convierte en tablas ordenadas y comprueba que no tienen errores antes de guardarlas.

## Qué hay aquí (en el orden en que se usan)

| Archivo | En una línea |
| --- | --- |
| `sec_client.py` | Pide a la SEC (el regulador de la bolsa de EE. UU.) las cuentas anuales oficiales (10-K) y las "traduce" a nombres que entiende el resto del programa. |
| `yahoo_client.py` | Pide a Yahoo Finance el precio de hoy, la capitalización y el sector. |
| `transformer.py` | Pasa los datos descargados a una tabla de pandas con nombres en `snake_case` y añade de dónde y cuándo salieron (trazabilidad). |
| `validator.py` | El control de calidad: comprueba que están todas las columnas, que no hay años repetidos y que activo = pasivo + patrimonio. Si algo falla, no se guarda nada. |

## Lo más importante de entender

- Cada empresa etiqueta sus cuentas a su manera, así que `sec_client.py` tiene una lista de etiquetas posibles por partida (`ETIQUETAS`) y usa la primera que tenga dato.
- Algunas partidas se construyen: deuda = deuda a largo + deuda a corto; beneficio bruto = ventas − coste (si la empresa no lo da).
- Si la SEC no tiene un dato, se deja vacío (sale "—" en la web). Nunca se inventa.

## Solo en el lab

- `url_10k(symbol)` (en `sec_client.py`): devuelve el enlace a la lista de 10-K originales de la empresa en la web de la SEC, para que cualquiera compruebe de dónde salen las cifras. No llama a internet: solo monta la dirección.
