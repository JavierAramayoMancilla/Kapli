# Plan por fases
Orden de recorte (si falta tiempo): capacidades del chat (último primero) → preguntas sugeridas.
No recortar: chat con voz, Kapli, tarjetas con Cómo llegar, Mis lugares.

## Fase 0 — Base
- [x] app.py (/, /api/datos), index.html con 2 vistas y nav de 2 botones, style.css base
- Criterio: `python app.py` muestra el header (ES/EN) y 2 pestañas; /api/datos muestra el JSON
- Skills: backend-flask, frontend-base

## Fase 1 — Datos (en paralelo con la 2)
- [x] tarija.json con datos reales (10 hosp., 10 lugares, 8 comidas, rutas, eventos, frases, emergencia)
- Criterio: tests/test_data.py en verde; coordenadas verificadas
- Skill: datos-tarija

## Fase 2 — Backend del chat
- [x] /api/chat con ids→datos reales; prompt con todos los datos y TASA_USD
- Criterio: pregunta ES y EN devuelve {texto, items}; tests/test_api.py en verde
- Skills: backend-flask, gemini-ids, testing

## Fase 3 — Vista Chat
- [x] Burbujas, voz entrada/salida, Kapli animado, tarjetas con Cómo llegar, ES/EN, sugeridas
- Criterio: hablas → Kapli responde con voz y boca animada → tarjeta abre Google Maps
- Skills: frontend-base, chat-voz

## Fase 4 — Vista Mis lugares
- [x] Guardar con GPS, mapa Leaflet, listar, borrar, Llevarme ahí
- [x] Mejoras de mapa: GPS en vivo pulsante con círculo de precisión (watchPosition/clearWatch), flyTo zoom 18 con invalidateSize previo, marcadores con L.divIcon por tipo (sin imágenes externas) y animación de caída/rebote con anillo ping de 2s al guardar
- Criterio: en celular con HTTPS, guardas un punto y «Llevarme ahí» abre la ruta
- Skill: mis-lugares

## Fase 5 — Capacidades del chat
- [x] Presupuesto, itinerario, emergencia, frases, eventos, rutas (solo prompt/datos)
- [x] Plus Clima: Open-Meteo con caché de 30m, tabla ES/EN, prompt con reglas (aire_libre, lluvia, calor) y enlace en pie
- Criterio: cada una responde bien por chat en ES y EN; tests de clima en verde
- Skill: chat-capacidades, backend-flask, gemini-ids

## Fase 6 — Cierre
- [ ] Pruebas en celular, deploy, video de respaldo, ensayo de pitch
- Criterio: docs/CHECKLIST.md completo; plan B listo
- Skill: demo-deploy
