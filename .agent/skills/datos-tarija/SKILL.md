---
name: datos-tarija
description: Úsala al crear, editar o validar tarija.json (hospedajes, lugares, comidas, rutas, eventos, frases, emergencia).
---
# Skill: datos-tarija

## Leer del README
Sección «Datos: tarija.json» únicamente.

## Reglas
- Cada elemento tiene `id` único: `hos_01`, `lug_01`, `com_01`, `evt_01`.
- Textos visibles con `{es, en}`. Precios aproximados en bolivianos.
- Calidad > cantidad: ~10 hospedajes, 10 lugares, 8 comidas, verificados.
- Verificar cada coordenada en Google Maps. Marcar como "verificar" fechas de eventos y números de emergencia.
- `rutas` de lugares/comidas solo con ids declarados en `rutas` (`vino`, `gastronomica`, `historica`).
- No pegar el JSON completo en el chat del agente: editar por bloques.

## Checklist
- [ ] `tests/test_data.py` en verde (ids únicos, lat/lng en rango, es/en presentes)
- [ ] Coordenadas verificadas por una persona
