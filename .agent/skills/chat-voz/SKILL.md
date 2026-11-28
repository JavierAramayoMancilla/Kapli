---
name: chat-voz
description: Úsala al tocar chat.js: enviar mensajes a /api/chat, burbujas, reconocimiento de voz (Web Speech), speechSynthesis y animación de boca de Kapli.
---
# Skill: chat-voz

## Leer del README
Bloque «Chat, voz y Kapli animado» y «Cómo trabajan juntas las tecnologías».

## Reglas
- STT: `es-BO` / `en-US` (si falla, `es-419`). Solo Chrome/Edge: si no hay soporte, avisar y dejar el texto.
- TTS: `speechSynthesis` (sin costo). Buscar voz del idioma; si no hay voz en español, probar `es-419`/`es-US`.
- Kapli alterna `kapli_cerrada.png` / `kapli_abierta.png` cada ~180 ms mientras habla; precargar ambas imágenes.
- El chat dibuja tarjetas y marcadores con `data.items`.
- Mostrar estado "cargando" y mensaje de error amable.

## Checklist
- [ ] Hablas → respuesta → Kapli habla con la boca animada
- [ ] Funciona en ES y EN
