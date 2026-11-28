# Estado del proyecto
Última actualización: 2026-11-28
Fase actual: 1 — Datos (en paralelo con Fase 2 — Backend del chat)

## Hecho
- Estructura, .env y Gemini funcionando
- Alcance reducido a 2 vistas: Chat y Mis lugares (docs/ALCANCE.md)
- Fase 0 completada: `app.py` (GET / y /api/datos), `static/index.html` con 2 vistas (#chat y #lugares), nav inferior con 2 botones, header sin modo oscuro, scripts en orden (core, i18n, mapa, tarjetas, puntos, chat), `static/style.css` sin modo oscuro y `static/js/core.js` con alternancia de vistas.

## En curso

## Bloqueos / dudas
- Definir TASA_USD
- Imágenes de Kapli en static/img/

## Próximo paso exacto
Fase 1: Poblar `tarija.json` con datos reales mínimos y verificar con `tests/test_data.py` (Skill: `datos-tarija`).
