---
name: mis-lugares
description: Úsala al tocar mapa.js o puntos.js: vista «Mis lugares», guardar coordenadas con GPS, mapa Leaflet, listar, borrar y Llevarme ahí.
---
# Skill: mis-lugares

## Leer
Del README: «Mapa base (Leaflet)» y función 16 (Mis puntos).

## Reglas
- Flujo: botón «Guardar este lugar» → GPS → nombre, tipo (`hospedaje|turistico|otro`) y nota → `localStorage` → marcador en el mapa.
- «Llevarme ahí» = `https://www.google.com/maps/dir/?api=1&destination=lat,lng&travelmode=walking`.
- Mostrar precisión (±m); si > 30 m, pedir confirmación. Aconsejar guardar en la puerta.
- `map.invalidateSize()` al mostrar la vista (si no, el mapa sale gris).
- GPS requiere HTTPS (ngrok/Render). Los puntos nunca van a un servidor.

## Checklist
- [ ] Guarda, lista, borra y «Llevarme ahí» abre Google Maps
- [ ] Marcadores aparecen en el mapa
