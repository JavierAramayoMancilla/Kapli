---
name: demo-deploy
description: Úsala en la fase final: despliegue en Render o local + ngrok, pruebas en celular, video de respaldo y ensayo del pitch.
---
# Skill: demo-deploy

## Leer del README
Secciones «Despliegue», «Checklist de pruebas» y «Problemas comunes».

## Reglas
- Opción segura para la demo: local + `ngrok http 5000` (HTTPS necesario para ubicación y micrófono).
- Render: build `pip install -r requirements.txt`, start `gunicorn app:app`, variables `GEMINI_API_KEY` y `GEMINI_MODEL`. Abrirlo minutos antes (el plan gratis duerme).
- Plan B: app local corriendo + video grabado.
- Guion del pitch en `docs/PITCH.md`: contar la historia «turista perdido → Mis puntos → vuelve a su hospedaje».

## Checklist
- [ ] `docs/CHECKLIST.md` completo en celular
- [ ] Video de respaldo grabado
