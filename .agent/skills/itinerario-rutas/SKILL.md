---
name: itinerario-rutas
description: Úsala al tocar itinerario.js: generador de itinerarios (/api/itinerario), PDF con window.print, QR por día y rutas temáticas.
---
# Skill: itinerario-rutas

## Leer del README
Funciones 13, 14 y 15 de la guía.

## Reglas
- Formulario: días 1–5, presupuesto bajo/medio/alto, intereses.
- Cada parada ya trae `item` con coordenadas reales (viene de Flask).
- PDF: `window.print()` + CSS `@media print` (ocultar todo menos `#resultadoIt`).
- QR con qrcodejs (cdnjs): un QR por día con `urlRutaDia`. Máx. 3–5 paradas por día (límite de Google Maps).
- `urlRutaDia` se reutiliza en rutas temáticas.

## Checklist
- [ ] Itinerario se genera, se ve en mapa, imprime a PDF y el QR abre la ruta en el celular
- [ ] Rutas temáticas filtran por `rutas` del JSON
