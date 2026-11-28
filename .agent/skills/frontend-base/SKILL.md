---
name: frontend-base
description: Úsala al crear o tocar index.html, style.css, core.js, i18n.js, tarjetas.js: layout, navegación inferior, tarjeta reutilizable, ES/EN, modo oscuro, preguntas sugeridas.
---
# Skill: frontend-base

## Leer del README
«Frontend: base común» y funciones 1, 2, 3 y 7 de la guía.

## Reglas
- Mobile-first, navegación inferior fija, **una sección visible a la vez**.
- Orden de scripts en index.html: `core → i18n → mapa → tarjetas → extras → ubicacion → chat → itinerario`. Todos clásicos (sin módulos), comparten globales.
- Una sola función `tarjeta(it, extra)` para chat, favoritos, rutas, cercanos.
- Colores siempre con variables CSS (si no, el modo oscuro se rompe).
- Textos fijos con `data-i18n`; el botón ES/EN llama a `renderTodo()`.
- Estado en `localStorage`: `idioma`, `tema`, `favoritos`, `puntos`.

## Checklist
- [ ] Funciona en celular (≈380 px)
- [ ] Cambio de idioma y de tema sin recargar
