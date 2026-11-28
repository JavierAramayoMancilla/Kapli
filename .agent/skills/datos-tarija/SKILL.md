---
name: datos-tarija
description: Úsala al crear, editar o validar tarija.json (hospedajes, lugares, comidas, rutas, eventos, frases, emergencia).
---
# Skill: datos-tarija

## Leer
Del README solo «Datos: tarija.json».

## Formato y campos de tarija.json
- `_meta`: Información global (`version`, `fecha_datos`, `nota`).
- `id` único con prefijo: `hos_01` (hospedajes), `lug_01` (lugares), `com_01` (comidas), `evt_01` (eventos).
- `nombre` y `nombre_en`: Nombre en español y traducción al inglés cuando corresponda (los nombres propios se preservan).
- `descripcion`: Objeto bilingüe `{ "es": "...", "en": "..." }`.
- `lat` y `lng`: Coordenadas dentro del rango geográfico de Tarija (-23.0 a -21.0 lat, -65.5 a -64.0 lng).
- `ubicacion_exacta`: Booleano. `true` si fue verificada; `false` si es aproximada (requiere corrección con Google Maps).
- `verificado`: Booleano. `true` si el dato está confirmado; `false` si debe validarse antes de la demo.
- `fuente`: Referencia de procedencia de los datos o coordenadas.
- Precios: `precio_desde_bs` (hospedajes), `precio_entrada_bs` (lugares), `precio_aprox_bs` (comidas). Números >= 0 o `null` si está "por confirmar".
- `precio_ref_usd`: Precio de referencia en dólares (opcional o de respaldo).
- `rutas`: Lista de IDs de rutas existentes (`vino`, `gastronomica`, `historica`, `naturaleza`).
- `eventos`: Lista con campo `meses` conteniendo enteros del 1 al 12.
- `frases`: Objetos con `{ "es": "...", "en": "..." }`.
- `emergencia`: Objetos con `nombre` `{ "es": "...", "en": "..." }`, `numero`, `fuente`, `verificado`.

## Reglas
- Calidad > cantidad: datos verificados o explícitamente marcados como no verificados.
- Si un dato no está en `tarija.json`, Kapli no lo sabrá.
- Editar siempre por bloques; no pegar el archivo JSON completo en el chat del agente.
- Nunca modificar coordenadas o precios inventando valores: usar `null` o `ubicacion_exacta: false`.

## Checklist
- [ ] tests/test_data.py en verde
- [ ] Coordenadas y precios pendientes documentados en `docs/DATOS_PENDIENTES.md`
