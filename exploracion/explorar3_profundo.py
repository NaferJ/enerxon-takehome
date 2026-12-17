"""Tercera pasada: inspección de casos concretos y consistencia de IDs."""
import pandas as pd

df = pd.read_excel("takehome_datos.xlsx")
df.columns = ["linea", "spool", "junta", "diametro", "estado", "f_armado", "f_soldadura", "f_end"]

print("=== A. Filas con estados raros ('OK', 'soldado?') ===")
raros = df[df["estado"].isin(["OK", "soldado?"])]
print(raros.to_string())

print("\n=== B. Diámetros negativos ===")
neg = df[df["diametro"] < 0]
print(neg[["linea", "spool", "junta", "diametro", "estado"]].to_string())

print("\n=== C. ¿El id de junta cuadra con las columnas linea/spool? ===")
# .str.startswith no acepta otra columna; comparamos fila a fila con una lista booleana
coincide_linea = [str(j).startswith(str(l) + "-") for j, l in zip(df["junta"], df["linea"])]
coincide_spool = [str(j).startswith(str(s) + "-") for j, s in zip(df["junta"], df["spool"])]
mal_linea = df[[not c for c in coincide_linea]]
mal_spool = df[[not c for c in coincide_spool]]
print("junta no arranca con su línea:", len(mal_linea))
if len(mal_linea):
    print(mal_linea[["linea", "spool", "junta", "estado"]].to_string())
print("junta no arranca con su spool:", len(mal_spool))
if len(mal_spool):
    print(mal_spool[["linea", "spool", "junta", "estado"]].head(20).to_string())

print("\n=== D. Spools que no arrancan con su línea ===")
mal_s = df[[not str(s).startswith(str(l)) for s, l in zip(df["spool"], df["linea"])]]
print(len(mal_s))
if len(mal_s):
    print(mal_s[["linea", "spool", "junta", "estado"]].head(20).to_string())

print("\n=== E. Conteo de juntas únicas ===")
print("juntas únicas:", df["junta"].nunique(), "de", len(df), "filas")

print("\n=== F. Estado de las juntas con diámetro negativo vs positivo mismo spool ===")
for _, r in neg.iterrows():
    compa = df[(df["spool"] == r["spool"]) & (df["junta"] != r["junta"])]
    print(f"{r['junta']} diam={r['diametro']} estado={r['estado']} | diámetros de otras juntas del spool: {sorted(compa['diametro'].unique())}")
