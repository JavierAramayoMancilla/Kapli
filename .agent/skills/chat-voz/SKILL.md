---
name: chat-voz
description: Úsala al tocar chat.js: enviar mensajes a /api/chat, burbujas, reconocimiento de voz, speechSynthesis y animación de boca de Kapli.
---
# Skill: chat-voz

## Leer
Del README: «Chat, voz y Kapli animado».

## Reglas
- STT `es-BO` / `en-US` (si falla, `es-419`). Solo Chrome/Edge; sin soporte → avisar y dejar el texto.
- TTS con `speechSynthesis`. Elegir voz del idioma. Textos largos (planes): hablar solo las primeras frases o permitir botón detener.
- Kapli alterna `kapli_cerrada.png` / `kapli_abierta.png` cada ~180 ms; precargar ambas.
- Dibujar tarjetas con `data.items`. Estados: cargando y error amable.
- Preguntas sugeridas = botones que envían texto al chat ("¿Dónde comer?", "Plan de 1 día").

## Checklist
- [ ] Hablas → Kapli responde con voz y boca animada
- [ ] Funciona en ES y EN
