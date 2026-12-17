"""Script exploratorio (no es entregable): inspecciona takehome_datos.xlsx
para entender su estructura antes de escribir el cálculo de avance."""
import pandas as pd

# pd.ExcelFile nos deja ver todas las hojas del libro, no solo la primera
xls = pd.ExcelFile("takehome_datos.xlsx")
print("Hojas:", xls.sheet_names)

for hoja in xls.sheet_names:
    df = xls.parse(hoja)
    print(f"\n=== Hoja '{hoja}': {len(df)} filas x {len(df.columns)} columnas ===")
    print("Columnas:", list(df.columns))
    print("\nTipos de datos por columna:")
    print(df.dtypes)
    # dataset pequeño: imprimimos todas las filas sin truncar
    with pd.option_context("display.max_rows", None, "display.width", 250):
        print("\nContenido completo:")
        print(df)
