# Estado del proyecto
Última actualización: 2026-11-28
Fase actual: 6 — Cierre

## Hecho
- Estructura, .env y Gemini funcionando
- Alcance reducido a 2 vistas: Chat y Mis lugares (docs/ALCANCE.md)
- Fase 0 completada y actualizada con diseño chapaco (interfaz, estilos y animaciones base).
- Fase 1 completada: `tarija.json` con datos reales (10 hosp., 14 lugares, 10 comidas, rutas, eventos, frases, emergencia), validación en `tests/test_data.py` en verde, reporte de pendientes en `docs/DATOS_PENDIENTES.md`, skill `datos-tarija` actualizada con nuevos campos y `app.py` optimizado para omitir tokens innecesarios (`_meta`, `fuente`, `precio_ref_usd`) y advertir sobre precios `null` y datos aproximados/no verificados.
- Fase 2 completada: endpoint `/api/chat` en `app.py` con mapeo de IDs a `INDEX`, prompt completo con todos los datos y `TASA_USD = 6.96`, validaciones y tests en `tests/test_api.py`.
- Skill `chat-voz` actualizada para reflejar la animación con `body.talking` y boca superpuesta.
- Fase 3 completada: Vista Chat implementada (burbujas, indicador escribiendo, fallback amable en ES/EN, función única `tarjeta()` en `tarjetas.js` con Google Maps, precios y nota aproximada, Web Speech API para STT con `es-BO`/`es-419`/`en-US` y `body.listening`, TTS con `speechSynthesis`, `body.talking` y botón detener voz, globo `#status`, preguntas sugeridas conectadas y soporte ES/EN persistido en `localStorage`).
- Corrección de animación de boca de Kapli: precarga de `kapli_cerrada.png` y `kapli_abierta.png`, alternancia en `kapli-avatar` cada 180 ms con `setInterval` al activarse `body.talking`, activación inmediata en `speechSynthesis.speak()`, persistencia fluida en cola de frases sin detenerse entre una y otra, y limpieza en `onend`/`onerror`/detener.
- Fase 4 completada: Vista Mis lugares implementada (captura GPS con advertencia de precisión > 30 m aconsejando guardar en la puerta, formulario con nombre, tipo y nota, almacenamiento local en `localStorage` clave `puntos`, mapa Leaflet centrado en Tarija con marcadores interactivos y `map.invalidateSize()` al mostrar sección, listado de lugares con enlace «Llevarme ahí» a pie y opción de borrar, soporte bilingüe ES/EN en `i18n.js` y privacidad garantizada sin llamadas al servidor).
- Mejora de mapa en Mis lugares: seguimiento GPS en vivo con `watchPosition` y `clearWatch` (punto azul pulsante y círculo de precisión `L.circle`), `flyTo` a zoom 18 precedido por `map.invalidateSize()`, marcadores personalizados `L.divIcon` por tipo (hospedaje, turístico, otro) sin imágenes externas, y animación CSS de caída/rebote junto a anillo "ping" expansivo durante 2 segundos al guardar nuevo punto.
- Fase 5 completada: Capacidades del chat implementadas sin endpoints nuevos mediante el prompt de Kapli en `app.py` y `tarija.json` (presupuesto con Bs/USD y costos aproximados, itinerario por horas y días con paradas, comidas y tarjetas con «Cómo llegar», lista de teléfonos de emergencia 110/119/118/911, frases útiles con traducción preparadas para lectura en voz alta, eventos filtrados por mes actual y rutas temáticas según bloque rutas). Preguntas sugeridas dinámicas en `chat.js` en ES y EN, y cobertura de tests en `tests/test_api.py` (18 tests en verde).
- Plus Clima (docs/ALCANCE.md) completado: función `obtener_clima()` con Open-Meteo para Tarija (lat -21.534, lng -64.734, current/daily 3 días), caché en memoria de 30 min, timeout de 3s y fallback resiliente sin romper el chat; tabla de traducción de códigos WMO (ES/EN); inyección de resumen de 3 líneas en el prompt con reglas para lluvia (priorizar `aire_libre: false` y avisar) y calor fuerte (horarios tempranos); enlace «Clima: Open-Meteo.com» en el pie; atributo `aire_libre` en `tarija.json` y cobertura completa en `tests/test_api.py` (24 tests en verde).

## En curso

## Bloqueos / dudas
- 30 ubicaciones aproximadas y 21 precios por confirmar documentados en `docs/DATOS_PENDIENTES.md`.

## Próximo paso exacto
Fase 6: Cierre — Pruebas en celular, deploy en Render/ngrok, video de respaldo y ensayo de pitch (Skill: `demo-deploy`).
