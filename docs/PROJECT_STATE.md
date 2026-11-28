# Estado del proyecto
Última actualización: 2026-11-28
Fase actual: 1 — Datos (en paralelo con Fase 3 — Vista Chat)

## Hecho
- Estructura, .env y Gemini funcionando
- Alcance reducido a 2 vistas: Chat y Mis lugares (docs/ALCANCE.md)
- Fase 0 completada y actualizada con diseño chapaco: paleta de colores con variables CSS, tipografías Fraunces/Nunito, escenario del capibara (240px) con boca superpuesta animada mediante `body.talking`, header con Kapli, chips de sugerencias, área de chat y vista Mis lugares con `#map` y botón estilizado.
- Fase 2 completada: endpoint `/api/chat` en `app.py` con mapeo de IDs a `INDEX`, prompt completo con todos los datos y `TASA_USD = 6.96`, validaciones (400 si vacío, máx 500 chars), manejo de errores 200 amigable ES/EN sin exponer API key, 3 datos de ejemplo en `tarija.json`, y tests en `tests/test_api.py` con mock pasando en verde.
- Skill `chat-voz` actualizada para reflejar la animación con `body.talking` y boca superpuesta.

## En curso

## Bloqueos / dudas
- Verificar valor definitivo de TASA_USD (actualmente 6.96)

## Próximo paso exacto
Fase 1: Poblar `tarija.json` con datos reales mínimos y verificar con `tests/test_data.py` (Skill: `datos-tarija`) o Fase 3: Conectar la interfaz del chat con `/api/chat` (Skill: `chat-voz`).
