# TL;DR — `src/llm/` (la IA)

**En una frase:** manda a Gemini (la IA gratuita de Google) la ficha con los ratios ya calculados y devuelve su explicación en español; en el lab, además, se comprueba que no se ha inventado ningún número.

## Qué hay aquí

| Archivo | En una línea |
| --- | --- |
| `explicador.py` | La función `explicar(ficha, instrucciones)`: envía la ficha a Gemini y devuelve el texto y el modelo que lo escribió. |
| `verificador.py` | **Lab:** `cifras_no_encontradas(texto, ficha)` busca cada número que escribe la IA y avisa de los que no están en la ficha. |

## Cómo funciona

- **Dos juegos de instrucciones:** `INSTRUCCIONES` (explicar una empresa) e `INSTRUCCIONES_COMPARAR` (lab: comparar dos). Las dos le prohíben calcular, inventar datos, decir si un ratio es "alto" o "bajo" y dar consejos de inversión. **Lab:** también le obligan a comparar solo con "mayor", "menor" o "igual" (nunca "mejor", "peor", "superior"...).
- **Si un modelo está saturado** (error 503 o 429) o tarda más de 20 segundos, prueba el siguiente de la lista `MODELOS`. Si fallan todos, da un error claro y la web sigue funcionando.
- **La clave** (`GEMINI_API_KEY`, en `.env`) va en una cabecera de la petición, nunca en la dirección: así no aparece en ningún mensaje de error.

## El verificador, en una idea

Compara números, no texto: "1,50" y "1,5" cuentan como la misma cifra. Si la lista sale vacía, todas las cifras de la explicación estaban en la ficha. Es la prueba automática de la regla de oro del proyecto.

## De dónde sale la ficha

La prepara `pipeline.ficha_empresa`: un texto con todas las cifras ya formateadas, igual que en la web. La IA no ve nada más. Para comparar, recibe las dos fichas seguidas.
