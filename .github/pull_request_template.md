## Issue

<!-- Closes NAF-XX para trabajo completo, Refs NAF-XX para trabajo parcial. -->

## Qué

<!-- Describe el cambio concretamente. -->

## Por qué

<!-- Explica el problema de usuario o de ingeniería. -->

## Alcance / No-objetivos

<!-- Qué incluye y qué deliberadamente no incluye. -->

## Impacto

<!-- ¿Cambia el resultado o la experiencia del entregable? -->

## Verificación

- `pytest` en verde desde la raíz
- `python avance.py` y `python errores.py` regeneran los CSV (si aplica)

## Merge checks

- Revisión del diff completo

## Rollback

<!-- Cómo se revierte este cambio de forma segura. -->

## Labels

- Categoría: `feature` / `ops` / `content` / `tooling` / `bug`

## Linear workflow

- El ticket pasa a **In Review** automáticamente al abrir el PR — sin cambios manuales.
- Un PR con `Closes` mueve el ticket a **Done** al mergear.
