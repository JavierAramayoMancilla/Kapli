---
name: backend-flask
description: Úsala al crear o modificar app.py (Flask): rutas /, /api/datos y /api/chat, errores y arranque.
---
# Skill: backend-flask

## Leer
docs/ALCANCE.md. Del README solo «Backend (Flask)».

## Reglas
- Todo el backend en `app.py`. Solo 3 rutas: `GET /`, `GET /api/datos`, `POST /api/chat`.
- NO crear `/api/itinerario`: los itinerarios los resuelve el chat.
- `/api/chat` nunca devuelve 500 al usuario: error → 200 con mensaje amable ES/EN.
- Validar: texto vacío → 400; texto máx. 500 caracteres.
- Puerto desde `PORT`; `host=0.0.0.0`. Producción: `gunicorn app:app`.
- Nunca imprimir ni exponer `GEMINI_API_KEY`.

## Checklist
- [ ] `python app.py` sirve `/` y `/api/datos`
- [ ] tests/test_api.py en verde
