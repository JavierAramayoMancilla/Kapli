---
name: demo-deploy
description: Úsala en la fase final: despliegue en Render o local + ngrok, pruebas en celular, video de respaldo y ensayo del pitch.
---
# Skill: demo-deploy

## Leer
Del README: «Despliegue», «Checklist de pruebas» y «Problemas comunes».

## Reglas
- Opción segura para la demo: local + `ngrok http 5000` (HTTPS para GPS y micrófono).
- Render: build `pip install -r requirements.txt`, start `gunicorn app:app`, variables `GEMINI_API_KEY` y `GEMINI_MODEL`. Abrirlo minutos antes.
- Plan B: app local + video grabado.
- Pitch: «turista perdido → guarda su hospedaje en Mis lugares → conversa con Kapli → vuelve».

## Checklist
- [ ] `docs/CHECKLIST.md` completo en celular
- [ ] Video de respaldo grabado
