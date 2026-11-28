# Estado del proyecto
Última actualización: 2026-11-28
Fase actual: 3 — Vista Chat

## Hecho
- Estructura, .env y Gemini funcionando
- Alcance reducido a 2 vistas: Chat y Mis lugares (docs/ALCANCE.md)
- Fase 0 completada y actualizada con diseño chapaco (interfaz, estilos y animaciones base).
- Fase 1 completada: `tarija.json` con datos reales (10 hosp., 14 lugares, 10 comidas, rutas, eventos, frases, emergencia), validación en `tests/test_data.py` en verde, reporte de pendientes en `docs/DATOS_PENDIENTES.md`, skill `datos-tarija` actualizada con nuevos campos y `app.py` optimizado para omitir tokens innecesarios (`_meta`, `fuente`, `precio_ref_usd`) y advertir sobre precios `null` y datos aproximados/no verificados.
- Fase 2 completada: endpoint `/api/chat` en `app.py` con mapeo de IDs a `INDEX`, prompt completo con todos los datos y `TASA_USD = 6.96`, validaciones y tests en `tests/test_api.py`.
- Skill `chat-voz` actualizada para reflejar la animación con `body.talking` y boca superpuesta.

## En curso

## Bloqueos / dudas
- 30 ubicaciones aproximadas y 21 precios por confirmar documentados en `docs/DATOS_PENDIENTES.md`.

## Próximo paso exacto
Fase 3: Vista Chat — Burbujas, reconocimiento de voz y síntesis con boca animada conectada a `/api/chat` y tarjetas interactivas (Skills: `frontend-base`, `chat-voz`).
