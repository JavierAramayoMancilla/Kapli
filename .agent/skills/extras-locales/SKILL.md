---
name: extras-locales
description: Úsala al tocar extras.js: clima (Open-Meteo), frases útiles, eventos, presupuesto, favoritos y números de emergencia.
---
# Skill: extras-locales

## Leer del README
Funciones 4, 5 (números), 6, 9, 11 y 12 de la guía.

## Reglas
- Clima: fetch directo del navegador a Open-Meteo; si falla, no romper la app (texto vacío).
- Frases: botón 🔊 por idioma (`es-ES` / `en-US`).
- Eventos: mes actual y siguiente; si no hay, mostrar todos.
- Presupuesto: `TASA_USD` configurable, acordar y verificar; mostrar "costos aproximados".
- Favoritos: guardar solo ids en `localStorage`.
- Orden de recorte si falta tiempo: eventos → presupuesto → (QR) → (rutas) → frases.

## Checklist
- [ ] Cada función funciona en ES y EN
- [ ] Presupuesto suma bien en Bs. y USD
