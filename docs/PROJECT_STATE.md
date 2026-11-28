# Estado del proyecto
Última actualización: 2026-11-28
Fase actual: 1 — Datos (en paralelo con Fase 2 — Backend del chat)

## Hecho
- Estructura, .env y Gemini funcionando
- Alcance reducido a 2 vistas: Chat y Mis lugares (docs/ALCANCE.md)
- Fase 0 completada y actualizada con diseño chapaco: paleta de colores con variables CSS, tipografías Fraunces/Nunito, escenario del capibara (240px) con boca superpuesta animada mediante `body.talking`, header con Kapli, chips de sugerencias, área de chat y vista Mis lugares con `#map` y botón estilizado.
- Skill `chat-voz` actualizada para reflejar la animación con `body.talking` y boca superpuesta.

## En curso

## Bloqueos / dudas
- Definir TASA_USD

## Próximo paso exacto
Fase 1: Poblar `tarija.json` con datos reales mínimos y verificar con `tests/test_data.py` (Skill: `datos-tarija`).
