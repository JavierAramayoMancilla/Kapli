---
name: gemini-ids
description: Úsala al tocar los prompts de Gemini, llamar_gemini, o la lógica ids→datos reales en /api/chat y /api/itinerario.
---
# Skill: gemini-ids

## Leer del README
`app.py`: bloques «Prompts», `llamar_gemini`, `armar_system` e `INDEX`. Y «Idea clave» en Arquitectura.

## Reglas
- La IA NUNCA inventa coordenadas ni precios: devuelve solo **IDs** (`hos_*`, `lug_*`, `com_*`); Flask los completa desde `INDEX`.
- IDs que no existan en `INDEX` se descartan en silencio.
- Salida siempre JSON (`response_mime_type="application/json"`), con `try/except`.
- Chat: respuestas ≤ 4 frases, máx. 4 ids. Itinerario: 3–5 paradas/día, hora HH:MM, ≥1 comida por día, sin hospedajes.
- Al IA se le pasan solo `hospedajes, lugares, comidas, eventos` (sin frases ni emergencia).
- Modelo desde `GEMINI_MODEL`; 429/cuota → mensaje amable, no reintentar en bucle.

## Checklist
- [ ] Pregunta en ES y EN devuelve `{texto, items}` con datos reales
- [ ] Ningún id inventado llega al frontend
- [ ] Tests con `llamar_gemini` mockeado
