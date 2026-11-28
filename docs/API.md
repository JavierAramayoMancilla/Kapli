# API
| Método | Ruta | Entrada | Salida |
|---|---|---|---|
| GET | /api/datos | — | tarija.json completo |
| POST | /api/chat | { texto (≤500), idioma } | { texto, items: [...] } |
| POST | /api/itinerario | { dias (1-5), presupuesto, intereses[], idioma } | { titulo, dias: [{ dia, paradas: [{ hora, nota, item }] }] } |

Errores: /api/chat siempre 200 con mensaje amable; texto vacío → 400. /api/itinerario falla → 500 con { error }.
