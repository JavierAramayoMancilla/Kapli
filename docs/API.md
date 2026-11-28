# API
| Método | Ruta | Entrada | Salida |
|---|---|---|---|
| GET | /api/datos | — | tarija.json completo |
| POST | /api/chat | { texto (≤500), idioma } | { texto, items: [...] } |

/api/chat siempre responde 200 con mensaje amable ante errores; texto vacío → 400.
