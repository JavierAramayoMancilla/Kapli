# Decisiones
- Gemini devuelve IDs; Flask completa datos reales (la IA no inventa coordenadas/precios).
- Voz de salida con speechSynthesis (sin /tts ni Gemini TTS).
- Clima: fetch directo a Open-Meteo desde el navegador (sin endpoint propio).
- Favoritos, puntos, idioma y tema en localStorage (sin base de datos ni cuentas).
- Backend en un solo app.py; frontend en varios .js clásicos por área para evitar conflictos de Git.
- Tests agrupados por área (test_api, test_data); frontend se prueba con docs/CHECKLIST.md.
