---
name: chat-voz
description: Úsala al tocar chat.js: enviar mensajes a /api/chat, burbujas, reconocimiento de voz, speechSynthesis y animación de boca de Kapli.
---
# Skill: chat-voz

## Leer
Del README: «Chat, voz y Kapli animado».

## Reglas
- STT `es-BO` / `en-US` (si falla, `es-419`). Solo Chrome/Edge; sin soporte → avisar y dejar el texto. Al escuchar: activar `document.body.classList.add("listening")` y removerla al finalizar o ante error.
- TTS con `speechSynthesis`. Elegir voz del idioma activo (`es` / `en`). Textos largos: hablar solo las primeras frases o permitir botón detener.
- Animación de boca de Kapli: se controla con la clase `talking` en `document.body` (boca `.capy-mouth` superpuesta sobre `.capy-img` animada vía CSS con `@keyframes mouth`). En `speechSynthesis`: activar `talking` en `utterance.onstart` y quitarla en `utterance.onend` y `utterance.onerror`.
- Dibujar tarjetas con `data.items`. Estados: cargando y error amable.
- Preguntas sugeridas con estilo `.chip`: botones que envían texto al chat.

## Checklist
- [ ] Hablas → Kapli responde con voz y boca animada (vía `body.talking`)
- [ ] Funciona en ES y EN
