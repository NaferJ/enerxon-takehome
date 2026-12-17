"""Segunda pasada exploratoria: chequeos sistemáticos de calidad de datos."""
import pandas as pd

df = pd.read_excel("takehome_datos.xlsx")
# alias ascii por comodidad al escribir código; los nombres reales tienen tildes/paréntesis
df.columns = ["linea", "spool", "junta", "diametro", "estado", "f_armado", "f_soldadura", "f_end"]

print("=== 1. Valores únicos ===")
print("Líneas:", sorted(df["linea"].dropna().unique()))
print("Conteo por línea:")
print(df["linea"].value_counts().sort_index())
print("\nEstados únicos:", sorted(str(e) for e in df["estado"].unique()))

# espacios al inicio/final son un clásico de digitación manual
con_espacios = df[df["estado"].astype(str) != df["estado"].astype(str).str.strip()]
print("Estados con espacios sobrantes:", len(con_espacios), "filas")

print("\n=== 2. Juntas duplicadas (misma junta, mismo spool) ===")
dupes = df[df.duplicated(subset=["spool", "junta"], keep=False)].sort_values(["spool", "junta"])
print(dupes[["linea", "spool", "junta", "estado", "f_armado", "f_soldadura", "f_end"]].to_string())

print("\n=== 3. Filas 100% idénticas ===")
print("Duplicados exactos:", df.duplicated().sum())

print("\n=== 4. Fechas en orden imposible ===")
inv1 = df[df["f_soldadura"] < df["f_armado"]]
inv2 = df[df["f_end"] < df["f_soldadura"]]
inv3 = df[df["f_end"] < df["f_armado"]]
print(f"soldadura antes que armado: {len(inv1)} filas")
print(inv1[["linea", "spool", "junta", "estado", "f_armado", "f_soldadura", "f_end"]].to_string())
print(f"END antes que soldadura: {len(inv2)} filas")
print(inv2[["linea", "spool", "junta", "estado", "f_armado", "f_soldadura", "f_end"]].to_string())

print("\n=== 5. Estado vs fechas: ¿cuadran? ===")
# patrón esperado de fechas no vacías por estado
esperado = {
    "pendiente": [],
    "armado": ["f_armado"],
    "soldado": ["f_armado", "f_soldadura"],
    "END aprobado": ["f_armado", "f_soldadura", "f_end"],
    "END rechazado": ["f_armado", "f_soldadura", "f_end"],
}
for _, r in df.iterrows():
    est = str(r["estado"]).strip()
    if est not in esperado:
        print(f"  [estado desconocido] {r['linea']} {r['spool']} {r['junta']}: '{r['estado']}'")
        continue
    cols_con_fecha = [c for c in ["f_armado", "f_soldadura", "f_end"] if pd.notna(r[c])]
    faltan = [c for c in esperado[est] if c not in cols_con_fecha]
    sobran = [c for c in cols_con_fecha if c not in esperado[est]]
    if faltan or sobran:
        print(f"  [inconsistente] {r['linea']} {r['spool']} {r['junta']} estado='{est}' faltan={faltan} sobran={sobran}")

print("\n=== 6. Rango de fechas (¿años raros?) ===")
for c in ["f_armado", "f_soldadura", "f_end"]:
    print(f"{c}: min={df[c].min()} max={df[c].max()}")

print("\n=== 7. Diámetros ===")
print(df["diametro"].describe())
print("Valores únicos:", sorted(df["diametro"].dropna().unique()))

print("\n=== 8. Nulos en columnas clave ===")
print(df[["linea", "spool", "junta", "diametro", "estado"]].isna().sum())
