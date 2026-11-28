---
name: datos-tarija
description: Úsala al crear, editar o validar tarija.json (hospedajes, lugares, comidas, rutas, eventos, frases, emergencia).
---
# Skill: datos-tarija

## Leer
Del README solo «Datos: tarija.json».

## Reglas
- `id` único: `hos_01`, `lug_01`, `com_01`, `evt_01`.
- Textos visibles con `{es, en}`. Precios aproximados en bolivianos.
- Calidad > cantidad: ~10 hospedajes, 10 lugares, 8 comidas, verificados.
- Verificar cada coordenada en Google Maps. Fechas de eventos y números de emergencia: marcar "verificar".
- Estos datos alimentan al chat: si un dato no está aquí, Kapli no lo sabe.
- Editar por bloques; no pegar el JSON completo en el chat del agente.

## Checklist
- [ ] tests/test_data.py en verde
- [ ] Coordenadas verificadas por una persona
