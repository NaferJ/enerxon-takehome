"""Verifica qué filas marcó el usuario en su copia anotada del Excel (por color de relleno)."""
import openpyxl

wb = openpyxl.load_workbook(r"C:\Users\NaferJ\Downloads\Copia de takehome_datos.xlsx")
ws = wb.active

buscadas = {
    "P-140-CS-S05-W06": "duplicado #2 (W06)",
    "P-180-DX-S04-W06": "segundo OK",
    "P-120-CS-S05-W06": "END sin fecha soldadura",
    "P-120-CS-S06-W04": "END sin fecha soldadura",
    "P-160-DX-S01-W04": "END sin fecha soldadura",
    "P-170-DX-S04-W01": "END sin fecha soldadura",
    "P-170-DX-S06-W04": "END sin fecha soldadura",
    "P-170-DX-S09-W02": "control: duplicado que SI marcaste",
    "P-110-DX-S03-W04": "control: primer OK",
    "P-180-DX-S01-W01": "control: soldado?",
}

for row in ws.iter_rows(min_row=2):
    junta = row[2].value
    if junta in buscadas:
        fills = set()
        for c in row:
            f = c.fill
            if f and f.fgColor and f.fgColor.rgb and str(f.fgColor.rgb) != "00000000":
                fills.add(str(f.fgColor.rgb))
        estado = fills if fills else "sin color"
        print(f"fila {row[0].row} {junta} [{buscadas[junta]}]: {estado}")
