# Explicación — prueba técnica ENERXON

## Qué hice

Primero exploré el Excel manualmente: creé una copia donde fui anotando por mi cuenta cada error que iba encontrando, mientras en paralelo se construían los scripts de exploración. Terminé mi revisión manual antes de ver los resultados del script, y al cruzar ambos encontré los casos que me habían pasado desapercibidos. Después clasifiqué los 6 tipos de errores en `errores.py` y decidí cómo tratar cada uno. También encontré el bug de la mini-app: filtraba por "END" en vez de "END aprobado", así que contaba las juntas rechazadas como terminadas. Medí su impacto sobre los datos reales: inflaba el avance reportado en promedio 19 puntos porcentuales, hasta 28 en la peor línea. Finalmente construí `avance.py`, que calcula el porcentaje de avance correcto después de aplicar las correcciones.

## Supuestos y tratamiento de errores

- **duplicados exactos**: dedupliqué, porque corresponden a un mismo evento capturado dos veces.
- **diámetros negativos**: les quité el signo usando el valor absoluto, porque un diámetro negativo no tiene sentido físico — además las demás juntas del mismo spool tienen el valor en positivo.
- **líneas inconsistentes**: reclasifiqué usando los primeros 8 caracteres del ID de la junta, porque el ID trae la línea escrita dentro y concuerda con el spool (2 celdas contra 1).
- **estados no existentes**: 'OK' se trató como END aprobado porque esas filas tienen las tres fechas del proceso completas. 'soldado?' solo se reportó, no se reclasificó: no cambia el cálculo porque terminada solo cuenta END aprobado.
- **fechas imposibles**: se reportan en errores.csv; el cálculo de avance usa el estado, no las fechas, así que no lo afectan.
- Lo normal sería confirmar cada corrección con el encargado de la captura para entender por qué se ingresaron datos incorrectos.

## Lo que no alcancé

No investigué con el dueño de los datos por qué entran estos errores al sistema; en producción sería lo primero que preguntaría. Tampoco agregué validaciones para errores que no aparecen en este archivo: la detección cubre las 6 clases encontradas, no necesariamente todas las posibles.

## Cómo usé la IA

Trabajé mi revisión manual en paralelo y sin ver los resultados de la IA; al comparar, noté que se me había escapado un duplicado (P-140-CS-S05-W06) que el script sí encontró. Usé la IA no solo como herramienta sino como guía: cada cambio fue revisado y comprendido antes del merge. La IA escribió el 85% del código; yo me encargué de las revisiones completas de los cambios, QA y verificaciones manuales. El proyecto usa las plantillas por defecto para la creación de issues, PRs y commits; los tickets se manejaron en Linear y la herramienta de desarrollo fue Devin by Cognition. El repositorio sigue las prácticas que ya manejo en mis otros repositorios y trabajos: conventional commits, PR reviews, verificaciones manuales, commits firmados con GPG. Incluso esta explicación siguió el mismo patrón: la estructura fue sugerida por la IA y el contenido es mío.

## Qué validaría antes de confiar en el resultado

Los tests usan valores calculados a mano de antemano, con casos pequeños donde la respuesta correcta ya se conoce. Hice conteo manual de una línea contra el Excel crudo y verifiqué que las 12 líneas suman exactamente las 373 juntas — no se perdió ni se inventó ninguna. Cada corrección se verificó contando cuántos problemas quedaban después de aplicarla. En producción validaría los datos al momento de captura, para que estos errores no entren al sistema en vez de detectarlos después.
