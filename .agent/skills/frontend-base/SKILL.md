---
name: frontend-base
description: Úsala al crear o tocar index.html, style.css, core.js, i18n.js o tarjetas.js: layout de 2 vistas, navegación, tarjeta reutilizable y ES/EN.
---
# Skill: frontend-base

## Leer
docs/ALCANCE.md. Del README: «Frontend: base común» y función 1 (ES/EN).

## Reglas
- Solo 2 vistas: `#chat` y `#lugares`. Navegación inferior con 2 botones. Una vista visible a la vez.
- Header: imagen de Kapli, nombre y botón ES/EN. SIN botón de modo oscuro.
- Orden de scripts: `core → i18n → mapa → tarjetas → puntos → chat`.
- Scripts clásicos (sin módulos). `tarjeta(it, extra)` es la única función de tarjeta.
- Mobile-first. Colores con variables CSS.
- `localStorage`: `idioma` y `puntos`.

## Checklist
- [ ] Se ve bien a ≈380 px
- [ ] ES/EN cambia interfaz sin recargar
