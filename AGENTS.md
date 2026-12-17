# AGENTS.md — enerxon-takehome

Repositorio de la prueba técnica ENERXON (una sola entrega, sin mantenimiento posterior).

## Convenciones

- Artefactos visibles al revisor en español (código, comentarios, documentación, mensajes de commit en formato Conventional Commits en español).
- Tickets de Linear en inglés (sistema de registro del usuario), ramas `tipo/naf-XX-slug`.
- Python 3.12 con entorno virtual en `.venv/`; dependencias pineadas en `requirements.txt`.

## Verificación

Antes de cerrar trabajo:

- `pytest` en verde desde la raíz.
- `python avance.py` y `python errores.py` regeneran los CSV sin errores.

## Datos

`takehome_datos.xlsx` es de solo lectura: jamás editarlo. Toda corrección de calidad de datos se hace en código y se documenta en `errores.csv` y `explicacion.md`.
