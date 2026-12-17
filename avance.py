"""Parte 1: cálculo de avance por línea.

Lee takehome_datos.xlsx, aplica las correcciones de calidad documentadas
y escribe avance.csv con columnas linea,pct_juntas,pct_pulgadas.

La lógica vive en funciones para que los tests puedan importarla sin
ejecutar el flujo completo (eso solo ocurre en el bloque main).
"""

import pandas as pd


def limpiar(df):
    """Aplica las correcciones de calidad documentadas y devuelve la tabla limpia.

    1. deduplicar filas exactas (mismo evento capturado dos veces)
    2. diámetros negativos son typos de signo: se usa el valor absoluto
    3. la línea correcta siempre está en los primeros 8 caracteres del ID
       de la junta (P-XXX-YY); donde la columna difiere, la columna es el typo
    4. 'OK' equivale a END aprobado (sus filas tienen las 3 fechas completas)
    """
    df = df.drop_duplicates()
    df["Diámetro (pulg)"] = df["Diámetro (pulg)"].abs()
    df["Línea"] = df["Junta"].str[:8]
    df["Estado"] = df["Estado"].replace("OK", "END aprobado")
    return df


def calcular_avance(df):
    """Calcula por línea el % de juntas y de pulgadas-diámetro terminadas.

    Una junta está terminada solo cuando su END está aprobado (enunciado).
    Devuelve una tabla con una fila por línea.
    """
    df = df.copy()
    # True vale 1 al sumar o multiplicar; False vale 0
    df["terminada"] = df["Estado"] == "END aprobado"
    df["pulgadas_terminadas"] = df["Diámetro (pulg)"] * df["terminada"]

    avance = df.groupby("Línea").agg(
        total_juntas=("Junta", "count"),
        juntas_terminadas=("terminada", "sum"),
        total_pulgadas=("Diámetro (pulg)", "sum"),
        pulgadas_terminadas=("pulgadas_terminadas", "sum"),
    )
    avance["pct_juntas"] = (avance["juntas_terminadas"] / avance["total_juntas"] * 100).round(1)
    avance["pct_pulgadas"] = (avance["pulgadas_terminadas"] / avance["total_pulgadas"] * 100).round(1)
    return avance.reset_index()


if __name__ == "__main__":
    df = limpiar(pd.read_excel("takehome_datos.xlsx"))
    avance = calcular_avance(df)

    salida = avance[["Línea", "pct_juntas", "pct_pulgadas"]]
    salida.columns = ["linea", "pct_juntas", "pct_pulgadas"]
    salida.to_csv("avance.csv", index=False, encoding="utf-8-sig")
    print(f"avance.csv escrito: {len(salida)} líneas, {int(avance['total_juntas'].sum())} juntas")
