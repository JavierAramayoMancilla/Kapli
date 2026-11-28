---
name: backend-flask
description: Úsala al crear o modificar app.py (Flask): rutas /, /api/datos, /api/chat, /api/itinerario, CORS, errores y arranque.
---
# Skill: backend-flask

## Leer del README (solo esto)
Sección «Backend (Flask)» y «Endpoints de la API». No leer el resto.

## Reglas
- Todo el backend vive en `app.py` (un solo archivo, ~130 líneas). No crear carpetas de backend.
- Rutas: `GET /`, `GET /api/datos`, `POST /api/chat`, `POST /api/itinerario`.
- `/api/chat` nunca devuelve 500 al usuario: ante error responde 200 con mensaje amable ES/EN.
- Validar entrada: texto vacío → 400; texto máx. 500 caracteres; días 1–5.
- Puerto desde `PORT`; `host=0.0.0.0`. Producción con `gunicorn app:app`.
- Nunca imprimir ni exponer `GEMINI_API_KEY`.

## Checklist
- [ ] `python app.py` levanta y `/` sirve `static/index.html`
- [ ] `/api/datos` devuelve `tarija.json`
- [ ] Tests de `tests/test_api.py` en verde
