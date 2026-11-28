---
name: testing
description: pytest con Gemini mockeado y reglas para agrupar tests. Úsala al crear o modificar tests o antes de cerrar una tarea.
---
# Skill: testing

## Archivos (pocos, por área)
- `tests/test_api.py`: /api/datos y /api/chat con `llamar_gemini` mockeado.
- `tests/test_data.py`: validación de `tarija.json`.
- Un test nuevo va en el archivo de su área; archivo nuevo solo para un área nueva.

## Reglas
- `conftest.py` define `GEMINI_API_KEY` y `GEMINI_MODEL` falsos ANTES de importar `app` y parchea `app.llamar_gemini`.
- Gemini siempre con mock.
- Frontend sin tests automáticos: se prueba con `docs/CHECKLIST.md`.
- Correr solo el archivo afectado; el set completo al cerrar tarea.

## Checklist
- [ ] `pytest` completo en verde
