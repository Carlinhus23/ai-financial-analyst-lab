# TL;DR — `learning/` (mis primeras prácticas)

**En una frase:** los scripts con los que aprendí lo básico antes de construir el programa de verdad; se guardan como histórico, pero no forman parte del analista.

## Qué hay aquí

| Archivo | Qué practicaba |
| --- | --- |
| `python_basis.py` | Python básico: variables, tipos, listas, funciones. |
| `api_test.py` | La primera petición a una API (una web de pruebas). |
| `secret_test.py` | Leer una clave secreta del archivo `.env`. |
| `api_exploration.py`, `fmp_balance_sheet.py` | Descargar balances de FMP y pasarlos a pandas. |
| `duck_test.py`, `duckdb_balance_sheet.py` | Conectar con DuckDB y guardar un balance. |
| `sql_exploration.py` | Consultas SQL de práctica sobre la base. |
| `test_fmp.py`, `__init__.py` | Una prueba del primer pipeline con FMP. |

## Para tener en cuenta

- **Están desfasados:** usan FMP, que ya no se usa, y nombres de funciones antiguos (`test_fmp.py` importa `fmp_client.py`, que se borró). Algunos ya no funcionan, y es normal.
- `pytest` y `ruff` ignoran esta carpeta a propósito (está en `pyproject.toml`), así que no molestan a los tests.
