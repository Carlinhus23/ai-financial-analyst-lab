# TL;DR — `src/financial/` (las fórmulas)

**En una frase:** aquí se calculan todos los ratios financieros, con fórmulas de Python que tienen tests; es la parte que demuestra que las cifras no las inventa la IA.

## Qué hay aquí

| Archivo | En una línea |
| --- | --- |
| `ratios.py` | Una función por ratio (o grupo de ratios), más los nombres, fórmulas y grupos que usa la web. |
| `calidad.py` | **Lab:** no calcula ratios; mira los que salen "—" y dice por qué (falta un dato en la SEC, patrimonio negativo...). |

## Los ratios, por familias (`GRUPOS_RATIOS`)

- **Endeudamiento:** deuda/activos, deuda/patrimonio.
- **Liquidez:** liquidez corriente, prueba ácida, ratio de caja.
- **Rentabilidad:** margen bruto, operativo y neto, ROA, ROE.
- **Eficiencia (lab):** rotación de activos, días de inventario.
- **Flujo de caja:** margen FCF, calidad del beneficio.
- **Crecimiento (lab):** de ventas y de beneficio neto respecto al año anterior.
- **Valoración:** PER (`calcular_per`).

## Las tres listas que usa la web

- `NOMBRES_RATIOS`: el nombre bonito de cada ratio.
- `FORMULAS_RATIOS` (lab): la fórmula en palabras; sale al pasar el ratón y en la página de Metodología.
- `GRUPOS_RATIOS` (lab): en qué bloque va cada ratio en la tabla de la empresa.

## Las reglas que conviene recordar

- Si el divisor es 0 o falta, el ratio sale vacío (NaN, "—" en la web), con `_dividir`.
- Si el patrimonio o el beneficio son negativos, algunos ratios no tienen sentido y también salen vacíos (`_dividir_si_positivo`).
- ROA, ROE y rotación de activos usan el balance de cierre del año, no la media.
- El crecimiento solo se calcula si hay un año anterior seguido de la misma empresa.
- `calcular_medianas_sector` (lab) da la mediana de cada ratio por sector, solo con 2 o más empresas: sirve de comparación sin decir "alto" o "bajo".
- Al final de `ratios.py` hay "agrupadores" (`calcular_ratios_balance`, etc.) que aplican varias fórmulas seguidas.
