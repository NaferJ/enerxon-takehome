"""Tests de avance.py con mundos en miniatura: datos inventados cuya
respuesta correcta se calcula a mano antes de escribir el test."""

import pandas as pd
import pytest

from avance import calcular_avance, limpiar


def fila(linea, junta, diametro, estado):
    """Construye una fila mínima con las columnas que usa el cálculo."""
    return {"Línea": linea, "Junta": junta, "Diámetro (pulg)": diametro, "Estado": estado}


def test_porcentajes_calculados_a_mano():
    # Mundo de 4 juntas en una línea:
    # 2 END aprobado chicas (2+2 pulg), 1 soldado grande (20), 1 END rechazado (16)
    # a mano: pct_juntas = 2/4 = 50.0 ; pct_pulgadas = 4/40 = 10.0
    df = pd.DataFrame([
        fila("L1", "L1-S01-W01", 2, "END aprobado"),
        fila("L1", "L1-S01-W02", 2, "END aprobado"),
        fila("L1", "L1-S01-W03", 20, "soldado"),
        fila("L1", "L1-S01-W04", 16, "END rechazado"),
    ])
    avance = calcular_avance(df).set_index("Línea")
    assert avance.loc["L1", "pct_juntas"] == pytest.approx(50.0)
    assert avance.loc["L1", "pct_pulgadas"] == pytest.approx(10.0)


def test_limpiar_deduplica_y_corrige():
    duplicada = fila("P-999-DX", "P-999-DX-S01-W01", 10, "soldado")
    df = pd.DataFrame([
        duplicada,
        duplicada,  # copia exacta: el mismo evento digitado dos veces
        fila("P-999-DX", "P-999-DX-S01-W02", -8, "armado"),  # typo de signo
        fila("LINEA-MALA", "P-999-DX-S01-W03", 4, "pendiente"),  # typo de línea
        fila("P-999-DX", "P-999-DX-S01-W04", 6, "OK"),  # estado fuera de catálogo
    ])
    limpio = limpiar(df)
    assert len(limpio) == 4  # la copia exacta desaparece
    assert (limpio["Diámetro (pulg)"] >= 0).all()  # no quedan negativos
    assert (limpio["Línea"] == "P-999-DX").all()  # la línea se reconstruye desde el ID
    assert "OK" not in limpio["Estado"].to_numpy()  # OK se reemplaza


def test_ok_cuenta_como_end_aprobado_en_el_calculo():
    # 2 juntas: una END aprobado y una OK (con el pipeline completo)
    # a mano: las 2 cuentan como terminadas -> pct_juntas = 100.0
    df = pd.DataFrame([
        fila("P-999-DX", "P-999-DX-S01-W01", 10, "END aprobado"),
        fila("P-999-DX", "P-999-DX-S01-W02", 10, "OK"),
    ])
    avance = calcular_avance(limpiar(df)).set_index("Línea")
    assert avance.loc["P-999-DX", "pct_juntas"] == pytest.approx(100.0)


def test_end_rechazado_no_cuenta_como_terminada():
    # espejo de la regla del enunciado: solo END aprobado termina una junta
    df = pd.DataFrame([
        fila("P-999-DX", "P-999-DX-S01-W01", 10, "END aprobado"),
        fila("P-999-DX", "P-999-DX-S01-W02", 10, "END rechazado"),
    ])
    avance = calcular_avance(limpiar(df)).set_index("Línea")
    assert avance.loc["P-999-DX", "pct_juntas"] == pytest.approx(50.0)
