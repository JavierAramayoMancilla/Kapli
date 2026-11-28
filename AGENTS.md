# Kapli — contexto del agente

## Qué es
Asistente web (celular primero) por voz y texto, ES/EN, para turistas en Tarija, Bolivia. Capibara chapaco animado. Recomienda hospedaje, lugares y comida, con mapa, "Cómo llegar" y "Mis puntos" (guardar coordenadas donde Google Maps no conoce el lugar).

## Stack
Flask + Gemini (app.py) · HTML/CSS/JS en static/ · datos en tarija.json · Leaflet · Web Speech + speechSynthesis · Open-Meteo · localStorage.
Idea clave: Gemini devuelve IDs; Flask completa datos reales. La IA no inventa coordenadas ni precios.

## Reglas clave
- Solo las 16 funcionalidades del README. Nada más.
- No recortar: chat con voz, Kapli, mapa/cómo llegar, estoy perdido, Mis puntos.
- API key solo en .env. Datos del usuario solo en localStorage.

## Archivos
- app.py · tarija.json · static/index.html · static/style.css
- static/js/: core, i18n, mapa, tarjetas, extras, ubicacion, chat, itinerario (en ese orden)
- tests/: test_api.py, test_data.py

## Dónde mirar
- Estado: docs/PROJECT_STATE.md · Plan: docs/PLAN.md · API: docs/API.md · Pruebas: docs/CHECKLIST.md
- README.md es grande: leer solo la sección que pida la skill.
- Skills: .agent/skills/ · Rules: .agent/rules/
- Sesión nueva: iniciar-sesion · Al terminar: cerrar-tarea · Cambio de fase: revisar-fase
