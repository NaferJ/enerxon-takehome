# Prueba técnica ENERXON — Nafer Montañez

Solución de la prueba técnica para el rol de Desarrollador de Software Junior.

## Estructura

```
avance.py           Script de la parte 1: calcula % de avance por línea -> avance.csv
errores.py          Script de la parte 2: detecta errores de digitación -> errores.csv
avance.csv          Resultado: linea,pct_juntas,pct_pulgadas
errores.csv         Resultado: junta,regla
test_avance.py      Tests de los cálculos con valores verificados a mano
explicacion.md      Explicación del trabajo, supuestos y validaciones (1 página)
app_bug/            Mini app web de la parte 3 (bug corregido, pytest en verde)
exploracion/        Scripts exploratorios usados antes de escribir el código final
docs/               Evidencia de la verificación manual de los datos
takehome_datos.xlsx Datos del proyecto (entregados por ENERXON)
ENUNCIADO_takehome.md  Enunciado original de la prueba
```

## Cómo ejecutar

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

python avance.py     # genera avance.csv
python errores.py    # genera errores.csv
pytest               # corre los tests (incluye app_bug/test_app.py)
```

La mini app web se ejecuta con `python app_bug/app.py` y queda en http://127.0.0.1:5000
