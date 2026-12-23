# TL;DR — `docs/` (las decisiones)

**En una frase:** el porqué de las decisiones importantes del proyecto, con su motivo y lo que se descartó; es material directo para la memoria del TFG.

## Qué hay aquí

| Archivo | En una línea |
| --- | --- |
| `decisiones.md` | El registro de decisiones, numeradas y con fecha. |

## Las 5 decisiones, en una línea cada una

1. **La IA nunca calcula cifras:** todo lo calcula Python con tests.
2. **SQL para los datos, Python para las fórmulas:** DuckDB guarda y une; Python calcula y valida.
3. **Django lee del motor:** los datos financieros no pasan a la base de Django.
4. **SEC y Yahoo en vez de FMP:** la SEC es oficial y gratis; FMP tenía demasiados límites.
5. **Gemini con API gratuita:** sin coste y funciona en cualquier ordenador.

Cuando tomemos una decisión nueva, se añade al final con fecha.
