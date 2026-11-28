---
name: gemini-ids
description: Úsala al tocar el prompt de Kapli, llamar_gemini o la lógica ids→datos reales en /api/chat.
---
# Skill: gemini-ids

## Leer
Del README: `app.py` (prompts, llamar_gemini, armar_system, INDEX) e «Idea clave» en Arquitectura.

## Reglas
- La IA NUNCA inventa coordenadas ni precios: devuelve solo **IDs**; Flask los completa desde `INDEX`. IDs inexistentes se descartan.
- Salida JSON (`response_mime_type="application/json"`) con `try/except`.
- A la IA se le pasan `hospedajes, lugares, comidas, rutas, eventos, frases, emergencia` (no solo los 3 primeros: el chat responde todo con estos datos).
- Respuestas cortas por defecto; si piden un plan/itinerario, texto por horas y hasta 8 ids.
- El tipo de cambio sale de una constante `TASA_USD` en `app.py`, inyectada en el prompt. La IA no inventa tasas.
- Modelo desde `GEMINI_MODEL`. 429/cuota → mensaje amable, sin reintentos en bucle.

## Checklist
- [ ] Pregunta en ES y EN devuelve `{texto, items}` con datos reales
- [ ] Ningún id inventado llega al frontend
- [ ] Tests con `llamar_gemini` mockeado
