---
name: mapa-ubicacion
description: Úsala al tocar mapa.js o ubicacion.js: Leaflet, marcadores, Cómo llegar, estoy perdido, lugares cercanos, Mis puntos y compartir ubicación.
---
# Skill: mapa-ubicacion

## Leer del README
Bloque «Mapa base (Leaflet)» y funciones 3, 5 (ubicación), 8, 10 y 16.

## Reglas
- `enlaceRuta(lat,lng)` = `https://www.google.com/maps/dir/?api=1&destination=lat,lng&travelmode=walking` (sirve con cualquier coordenada).
- Llamar `map.invalidateSize()` al mostrar la sección del mapa (si no, se ve gris).
- Geolocalización requiere HTTPS (ngrok/Render). Mostrar siempre la precisión (±m).
- Mis puntos: guardar en `localStorage` (nunca en servidor); avisar si precisión > 30 m; aconsejar guardar en la puerta.
- «Estoy perdido» y «Mis puntos» NO se recortan: son parte de la historia del pitch.

## Checklist
- [ ] Tarjeta → Cómo llegar abre Google Maps
- [ ] Estoy perdido: posición, precisión, cercanos y volver al hospedaje
- [ ] Mis puntos: guarda, lista, borra y «Llevarme ahí»
