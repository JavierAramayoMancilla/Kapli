# Kapli — contexto del agente

## Qué es
Asistente web (celular primero) por voz y texto, ES/EN, para turistas en Tarija, Bolivia. Capibara chapaco animado. Recomienda hospedaje, lugares y comida, y permite guardar puntos propios por GPS.

## Alcance (manda docs/ALCANCE.md, no el README)
- 2 vistas: **Chat** y **Mis lugares**.
- Presupuesto, itinerario, emergencia, frases, eventos y rutas: SOLO por chat (prompt + tarija.json).

## Stack
Flask + Gemini (app.py) · HTML/CSS/JS en static/ · tarija.json · Leaflet · Web Speech + speechSynthesis · localStorage.
Idea clave: Gemini devuelve IDs; Flask completa datos reales.

## Archivos
- app.py · tarija.json · static/index.html · static/style.css
- static/js/: core, i18n, mapa, tarjetas, puntos, chat (en ese orden)
- tests/: test_api.py, test_data.py

## Dónde mirar
- Alcance: docs/ALCANCE.md · Estado: docs/PROJECT_STATE.md · Plan: docs/PLAN.md · API: docs/API.md · Pruebas: docs/CHECKLIST.md
- README: solo la sección que pida la skill.
- Skills: .agent/skills/ · Rules: .agent/rules/
- Sesión nueva: iniciar-sesion · Al terminar: cerrar-tarea · Cambio de fase: revisar-fase
