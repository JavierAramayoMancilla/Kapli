# Plan por fases (3 h)
Recorte si falta tiempo: eventos → presupuesto → QR → rutas temáticas → frases.
No recortar: chat con voz, Kapli, mapa/cómo llegar, estoy perdido, Mis puntos.

## Fase 0 — Base (0:00–0:20)
- [ ] Repo, ramas, esqueleto Flask + index.html, imágenes de Kapli, formato del JSON acordado
- Criterio: `python app.py` sirve una página en `/`
- Skill: backend-flask

## Fase 1 — Datos (0:20–0:50, en paralelo con fase 2)
- [ ] tarija.json con datos reales mínimos (10 hosp., 10 lugares, 8 comidas, rutas, eventos, frases, emergencia)
- Criterio: tests/test_data.py en verde; coordenadas verificadas
- Skill: datos-tarija

## Fase 2 — Backend con Gemini (0:20–0:50)
- [ ] /api/datos, /api/chat, /api/itinerario; ids→datos reales
- Criterio: pregunta ES y EN devuelve {texto, items} con datos reales; tests/test_api.py en verde
- Skills: backend-flask, gemini-ids, testing

## Fase 3 — Núcleo del frontend (0:50–1:20)
- [ ] Layout + navegación, chat, voz entrada/salida, Kapli animado, tarjeta con Cómo llegar, mapa Leaflet
- Criterio: hablas → Kapli responde con voz y boca animada → tarjeta abre ruta en Google Maps
- Skills: frontend-base, chat-voz, mapa-ubicacion

## Fase 4 — Utilidades rápidas (1:20–1:50)
- [ ] 1 ES/EN · 2 sugeridas · 7 modo oscuro · 4 clima · 5 emergencia · 6 frases
- Criterio: cada una funciona en ES y EN
- Skills: frontend-base, extras-locales

## Fase 5 — Ubicación (1:50–2:20)
- [ ] 8 estoy perdido · 10 cercanos · 16 Mis puntos · 12 favoritos
- Criterio: HTTPS; guardar punto, volver con «Llevarme ahí»; estoy perdido muestra posición y cercanos
- Skills: mapa-ubicacion, extras-locales

## Fase 6 — Itinerarios y rutas (2:20–2:45)
- [ ] 13 generador · 14 PDF/QR · 15 rutas temáticas · 9 presupuesto · 11 eventos
- Criterio: itinerario se genera, imprime y QR abre ruta en el celular
- Skills: itinerario-rutas, extras-locales

## Fase 7 — Cierre (2:45–3:00)
- [ ] Pruebas en celular (docs/CHECKLIST.md), deploy, video de respaldo, ensayo de pitch
- Criterio: checklist completo; plan B listo
- Skill: demo-deploy
