# Alcance (sustituye la sección «Alcance» del README)

## Dentro
1. **Vista Chat**: texto y voz, ES/EN, Kapli animado, preguntas sugeridas, tarjetas con «Cómo llegar» (Google Maps).
2. **Vista Mis lugares**: guardar punto con GPS (nombre, tipo, nota), mapa con marcadores, listar, borrar, «Llevarme ahí».
3. **Por chat (sin pantallas)**: presupuesto (Bs. y USD), itinerario por días, emergencia, frases útiles, eventos, rutas temáticas.

## Fuera (ignorar)
Favoritos, estoy perdido, cercanos ordenados, modo oscuro, PDF/QR, pestañas de presupuesto/eventos/frases/emergencia/itinerario, endpoint /api/itinerario.

## Plus (solo si sobra tiempo, siempre vía chat)
- Clima: el backend consulta Open-Meteo y lo inyecta al prompt.
- Ubicación al chat: enviar coordenadas para «¿qué hay cerca?».
- Puntos al chat: «llévame a mi hospedaje».
