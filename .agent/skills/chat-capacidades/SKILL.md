---
name: chat-capacidades
description: Úsala cuando haya que lograr que Kapli responda por chat: presupuesto, itinerario por días, emergencia, frases útiles, eventos o rutas temáticas (todo vía prompt, sin pantallas nuevas).
---
# Skill: chat-capacidades

## Idea
Estas funciones NO tienen pestaña ni endpoint propio: se logran con el prompt de Kapli y los datos de `tarija.json`.

## Cómo
- Presupuesto: usa precios del JSON y `TASA_USD` (constante en `app.py`); mostrar Bs. y USD, "costos aproximados".
- Itinerario: por días y horas, 3–5 paradas/día, ≥1 comida, solo ids del JSON. Los ids se devuelven como tarjetas con «Cómo llegar».
- Emergencia: lista números de `emergencia`.
- Frases: da la frase y su traducción de `frases` (Kapli puede leerla en voz alta).
- Eventos y rutas: filtrar por mes actual / por `rutas` del JSON.
- Para cada una añadir 1–2 preguntas sugeridas en chat.js.

## Reglas
- No agregar pantallas ni endpoints. Si falta un dato, añadirlo a `tarija.json`, no al prompt.
- Probar cada capacidad en ES y EN.

## Checklist
- [ ] Cada capacidad responde bien por chat, en ES y EN
