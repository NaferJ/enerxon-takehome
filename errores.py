"""Parte 2: auditoría de calidad de datos.

Lee takehome_datos.xlsx, aplica las reglas de detección de errores de
digitación y escribe errores.csv con una fila por hallazgo (junta, regla).
"""

import pandas as pd

df = pd.read_excel("takehome_datos.xlsx")

hallazgos = []


def reportar(juntas, regla):
    """Registra un hallazgo por cada junta afectada por la regla."""
    for junta in juntas:
        hallazgos.append({"junta": junta, "regla": regla})


# Detector 1: diámetros negativos (typo de signo)
reportar(df[df["Diámetro (pulg)"] < 0]["Junta"], "diámetro negativo")

# Detector 2: filas duplicadas exactas; se reporta una vez por junta
reportar(df[df.duplicated(keep=False)]["Junta"].unique(), "fila duplicada exacta")

# Detector 3: estados fuera del catálogo válido
catalogo = {"pendiente", "armado", "soldado", "END aprobado", "END rechazado"}
reportar(df[~df["Estado"].isin(catalogo)]["Junta"], "estado fuera de catálogo")

# Detector 4: fechas imposibles (soldadura anterior a armado)
reportar(
    df[df["Fecha soldadura"] < df["Fecha armado"]]["Junta"],
    "soldadura anterior a armado",
)

# Detector 5: estado END sin fecha de armado o soldadura
mascara_end_incompleto = df["Estado"].isin(["END aprobado", "END rechazado"]) & (
    df["Fecha armado"].isna() | df["Fecha soldadura"].isna()
)
reportar(df[mascara_end_incompleto]["Junta"], "estado END con fechas incompletas")

# Detector 6: línea inconsistente con el ID de la junta
mascara_inconsistentes = [not j.startswith(l) for j, l in zip(df["Junta"], df["Línea"])]
reportar(df[mascara_inconsistentes]["Junta"], "línea inconsistente con ID de junta")

salida = pd.DataFrame(hallazgos)
salida.to_csv("errores.csv", index=False, encoding="utf-8-sig")
print(f"errores.csv: {len(salida)} hallazgos")
print(salida["regla"].value_counts().to_string())
