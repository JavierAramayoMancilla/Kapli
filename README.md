# 🦫 Kapli — Tu guía turístico por voz en Tarija

> Asistente virtual con chat de voz y texto para turistas que llegan a Tarija, Bolivia. Kapli, un capibara vestido de chapaco, te dice dónde dormir, qué comer, qué visitar y cómo llegar, en **español** e **inglés**, y te ayuda a **no perderte** guardando los puntos que Google Maps no conoce.

![Estado](https://img.shields.io/badge/estado-hackathon-orange)
![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Flask](https://img.shields.io/badge/Flask-backend-black)
![Licencia](https://img.shields.io/badge/licencia-MIT-green)

---

## 📑 Tabla de contenidos

1. [Contexto y problema](#-contexto-y-problema)
2. [Qué es Kapli](#-qué-es-kapli)
3. [Alcance: funcionalidades](#-alcance-funcionalidades)
4. [Arquitectura](#-arquitectura)
5. [Stack tecnológico](#-stack-tecnológico)
6. [Cómo trabajan juntas las tecnologías](#-cómo-trabajan-juntas-las-tecnologías)
7. [Estructura del proyecto](#-estructura-del-proyecto)
8. [Instalación y ejecución](#-instalación-y-ejecución)
9. [Variables de entorno](#-variables-de-entorno)
10. [Datos: `tarija.json`](#-datos-tarijajson)
11. [Backend (Flask)](#-backend-flask)
12. [Frontend: base común](#-frontend-base-común)
13. [Guía de implementación por funcionalidad](#-guía-de-implementación-por-funcionalidad)
14. [Endpoints de la API](#-endpoints-de-la-api)
15. [Organización del equipo](#-organización-del-equipo)
16. [Plan de desarrollo (3 horas)](#-plan-de-desarrollo-3-horas)
17. [Despliegue](#-despliegue)
18. [Checklist de pruebas](#-checklist-de-pruebas)
19. [Problemas comunes](#-problemas-comunes)
20. [Límites y consideraciones](#-límites-y-consideraciones)
21. [Licencia](#-licencia)

---

## 🌎 Contexto y problema

Cuando un turista llega a una ciudad que no conoce, suele sentirse perdido: no sabe dónde hospedarse, cuánto cuesta, qué visitar, qué comer ni cómo moverse. La información está dispersa, casi siempre en un solo idioma y rara vez es local o confiable.

En Bolivia hay un problema extra: **muchos hospedajes y lugares no tienen una dirección o punto reconocible en Google Maps**, así que el turista puede salir a pasear y no saber cómo volver.

**Kapli** resuelve esto en el **departamento de Tarija**, una región con identidad cultural muy fuerte: la cultura chapaca, la ruta del vino y singani y una gastronomía propia.

## 🎯 Qué es Kapli

Kapli es un asistente conversacional web, pensado primero para celular, con el que el turista puede **hablar o escribir** y recibir recomendaciones reales sobre Tarija. Además de conversar, ofrece herramientas prácticas: mapa, rutas, itinerarios, presupuesto, modo emergencia y un sistema para **guardar puntos propios por coordenadas**.

El personaje es un **capibara vestido de chapaco** que se anima mientras habla, lo que da identidad cultural y vuelve la experiencia cercana y memorable.

## ✨ Alcance: funcionalidades

El proyecto implementa **únicamente** lo siguiente. No se agrega nada más.

### Base del proyecto

| Base | Descripción |
|---|---|
| Chat por voz y texto | Entrada con micrófono o teclado; Kapli responde en texto y voz |
| Kapli animado | Cambia la imagen de la boca mientras habla |
| Datos de Tarija | Hospedajes con precios aproximados, lugares turísticos y comidas típicas |
| Mapa | Leaflet + OpenStreetMap con marcadores |

### Funcionalidades

| # | Función | Qué hace |
|---|---|---|
| 1 | **Botón ES/EN** | Cambia idioma de voz, respuestas e interfaz |
| 2 | **Preguntas sugeridas** | Botones como "¿Dónde comer?" o "Plan de 1 día" |
| 3 | **Cómo llegar** | Abre la ruta en Google Maps desde cada tarjeta |
| 4 | **Clima de Tarija** | Temperatura y consejo del día |
| 5 | **Modo emergencia** | Números útiles y botón para compartir ubicación |
| 6 | **Frases útiles** | Lista bilingüe que Kapli dice en voz alta |
| 7 | **Modo oscuro** | Cambia el tema de la interfaz |
| 8 | **Modo "estoy perdido"** | Muestra dónde está el turista y qué hay cerca |
| 9 | **Calculadora de presupuesto** | Suma hospedaje, comidas y actividades en Bs. y USD |
| 10 | **Lugares cercanos ordenados** | Lista de sitios por distancia al turista |
| 11 | **Eventos y festividades** | Qué pasa según el mes (Vendimia, San Roque, etc.) |
| 12 | **Favoritos** | El turista guarda lugares para su viaje |
| 13 | **Generador de itinerarios** | Plan por días según tiempo, presupuesto e intereses |
| 14 | **Compartir itinerario** | Descarga en PDF o QR |
| 15 | **Rutas temáticas** | Ruta del vino, gastronómica, histórica |
| 16 | **Marca tu lugar ("Mis puntos")** | Guarda coordenadas de su hospedaje u otros lugares y permite volver con "Llevarme ahí" |

## 🏗️ Arquitectura

```
┌───────────────────── NAVEGADOR (Frontend) ─────────────────────┐
│  HTML + CSS + JavaScript                                        │
│  · Voz → texto: Web Speech API (SpeechRecognition)              │
│  · Texto → voz: speechSynthesis                                 │
│  · Mapa: Leaflet + OpenStreetMap                                │
│  · Ubicación: navigator.geolocation                             │
│  · Clima: Open-Meteo (fetch directo)                            │
│  · Guardado local: localStorage (favoritos, puntos, tema, idioma)│
└───────────────────────────────┬─────────────────────────────────┘
                                │ HTTPS (JSON)
┌───────────────────────────────▼─────────────────────────────────┐
│  BACKEND: Python + Flask                                         │
│  · GET  /api/datos       → entrega tarija.json                   │
│  · POST /api/chat        → Gemini + datos de Tarija              │
│  · POST /api/itinerario  → Gemini + datos de Tarija              │
└───────────────────────────────┬─────────────────────────────────┘
                                │
                   Gemini API (capa gratuita)
```

**Idea clave:** la IA nunca inventa coordenadas ni precios. Gemini devuelve **IDs** de lugares que existen en `tarija.json`, y Flask completa los datos reales (nombre, coordenadas, precio). Así los mapas y las rutas siempre son correctos.

## 🧰 Stack tecnológico

| Capa | Tecnología | Función |
|---|---|---|
| Frontend | HTML, CSS, JavaScript | Interfaz responsive |
| Backend | Python, Flask, flask-cors | API y protección de la API key |
| IA | Gemini API (Google AI Studio) | Chat e itinerarios, en español e inglés |
| Voz → texto | Web Speech API | Reconocimiento de voz (`es-BO`, `en-US`) |
| Texto → voz | `speechSynthesis` | Voz de Kapli y frases útiles |
| Datos | `tarija.json` | Hospedajes, lugares, comidas, rutas, eventos, frases y emergencias |
| Mapas | Leaflet + OpenStreetMap | Mapa y marcadores |
| Rutas | Enlaces de Google Maps | "Cómo llegar" sin API key |
| Ubicación | Geolocation API | Estoy perdido, cercanos y Mis puntos |
| Clima | Open-Meteo | Clima actual sin API key |
| QR | qrcodejs (cdnjs) | QR del itinerario |
| PDF | `window.print()` + CSS de impresión | Itinerario descargable |
| Almacenamiento local | `localStorage` | Favoritos, puntos, tema e idioma |
| Hosting | Render o local + ngrok | Despliegue gratuito |
| Control de versiones | Git y GitHub | Trabajo en equipo |

> Todo el stack usa herramientas **gratuitas o con capa gratuita**. El proyecto no requiere gastar dinero.

## 🔗 Cómo trabajan juntas las tecnologías

Ejemplo: el turista dice *"¿Dónde puedo comer algo típico?"*

1. **Navegador:** la Web Speech API convierte la voz en texto.
2. **Navegador → Flask:** `fetch("/api/chat", {texto, idioma})`.
3. **Flask:** arma el prompt con las instrucciones de Kapli y los datos de `tarija.json`, y llama a Gemini con la API key guardada en el servidor.
4. **Gemini:** responde un JSON como `{ "texto": "...", "ids": ["com_01", "lug_03"] }`.
5. **Flask:** busca esos IDs en `tarija.json` y devuelve `{ texto, items: [...] }` con datos reales.
6. **Navegador:** muestra el texto, dibuja tarjetas (con **Cómo llegar** y **Favorito**), coloca marcadores en Leaflet y pronuncia la respuesta con `speechSynthesis`.
7. **Kapli:** mientras habla, alterna las imágenes de boca cerrada y abierta.

Ninguna pieza se "instala dentro" de otra: el navegador habla con Flask por HTTP y Flask habla con Gemini.

## 📁 Estructura del proyecto

```
kapli/
├── app.py                 # Backend Flask
├── tarija.json            # Datos de Tarija
├── requirements.txt
├── .env                   # Claves (NO se sube a GitHub)
├── .env.example
├── .gitignore
├── README.md
└── static/
    ├── index.html         # Interfaz
    ├── style.css          # Estilos, modo oscuro, impresión
    ├── app.js             # Lógica principal
    └── img/
        ├── kapli_cerrada.png
        └── kapli_abierta.png
```

## 🚀 Instalación y ejecución

**Requisitos:** Python 3.10+, Git, **Chrome o Edge** (para reconocimiento de voz) y una API key de Gemini.

```bash
# 1. Clonar
git clone https://github.com/<usuario>/kapli.git
cd kapli

# 2. Entorno virtual
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Dependencias
pip install -r requirements.txt

# 4. Variables de entorno
cp .env.example .env            # edita .env y pon tu API key

# 5. Ejecutar
python app.py
```

Abre `http://localhost:5000` en Chrome.

**Probar desde un celular:** `ngrok http 5000` te da una URL HTTPS pública (necesaria para ubicación y micrófono fuera de `localhost`).

**`requirements.txt`**

```
flask
flask-cors
google-genai
python-dotenv
gunicorn
```

**`.gitignore`** (mínimo)

```
.env
venv/
__pycache__/
```

## 🔐 Variables de entorno

```env
GEMINI_API_KEY=tu_clave_aqui
GEMINI_MODEL=nombre_del_modelo_de_texto
```

> ⚠️ Crea la API key en **Google AI Studio** y revisa allí el nombre del modelo vigente y las cuotas gratuitas, porque cambian con frecuencia. **Nunca subas `.env` a GitHub.**

## 🗂️ Datos: `tarija.json`

Es el corazón del proyecto: **datos reales de Tarija**. Mejor pocos y verificados (10 hospedajes, 10 lugares, 8 comidas) que muchos inventados.

Reglas:
- Cada elemento tiene un **`id` único** (`hos_01`, `lug_01`, `com_01`...).
- Los textos que ve el turista llevan `es` y `en`.
- Los precios son **aproximados** y en bolivianos.
- Verifica cada coordenada en Google Maps antes de usarla.

```json
{
  "centro": { "lat": -21.5355, "lng": -64.7296 },

  "rutas": [
    { "id": "vino",         "icono": "🍇", "nombre": { "es": "Ruta del vino y singani", "en": "Wine and singani route" } },
    { "id": "gastronomica", "icono": "🍲", "nombre": { "es": "Ruta gastronómica",       "en": "Food route" } },
    { "id": "historica",    "icono": "🏛️", "nombre": { "es": "Ruta histórica",          "en": "Historic route" } }
  ],

  "hospedajes": [
    {
      "id": "hos_01",
      "nombre": "Nombre del hospedaje",
      "tipo": "hotel",
      "precio_desde_bs": 150,
      "zona": "Centro",
      "lat": -21.5355,
      "lng": -64.7296,
      "descripcion": { "es": "Breve descripción", "en": "Short description" },
      "contacto": ""
    }
  ],

  "lugares": [
    {
      "id": "lug_01",
      "nombre": "Plaza Luis de Fuentes",
      "categoria": "historico",
      "rutas": ["historica"],
      "precio_entrada_bs": 0,
      "horario": "24 h",
      "lat": -21.5355,
      "lng": -64.7296,
      "descripcion": { "es": "Plaza principal de Tarija", "en": "Tarija's main square" }
    }
  ],

  "comidas": [
    {
      "id": "com_01",
      "nombre": "Nombre del plato o snack",
      "tipo": "plato",
      "precio_aprox_bs": 35,
      "donde_probarlo": "Mercado Central",
      "rutas": ["gastronomica"],
      "lat": -21.5340,
      "lng": -64.7290,
      "descripcion": { "es": "Qué es y de qué está hecho", "en": "What it is and what it is made of" }
    }
  ],

  "eventos": [
    {
      "id": "evt_01",
      "nombre": "Vendimia",
      "meses": [2, 3],
      "descripcion": { "es": "Descripción (verificar fechas)", "en": "Description (verify dates)" }
    },
    {
      "id": "evt_02",
      "nombre": "Fiesta de San Roque",
      "meses": [8, 9],
      "descripcion": { "es": "Descripción (verificar fechas)", "en": "Description (verify dates)" }
    }
  ],

  "frases": [
    { "es": "¿Cuánto cuesta?",    "en": "How much is it?" },
    { "es": "Necesito ayuda",     "en": "I need help" },
    { "es": "¿Dónde está el baño?", "en": "Where is the restroom?" },
    { "es": "Quiero ir a la plaza", "en": "I want to go to the square" }
  ],

  "emergencia": [
    { "nombre": { "es": "Policía",    "en": "Police" },    "numero": "110" },
    { "nombre": { "es": "Ambulancia", "en": "Ambulance" }, "numero": "118" },
    { "nombre": { "es": "Bomberos",   "en": "Fire department" }, "numero": "119" }
  ]
}
```

> Las coordenadas, los números y las fechas del ejemplo son **referenciales**: verifícalos antes de la demo.

## 🐍 Backend (Flask)

`app.py` completo:

```python
import os
import json
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

app = Flask(__name__, static_folder="static", static_url_path="")
CORS(app)

MODEL = os.getenv("GEMINI_MODEL")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# ---------- Datos ----------
with open("tarija.json", encoding="utf-8") as f:
    DATOS = json.load(f)

# Índice id -> elemento (hospedajes, lugares y comidas)
INDEX = {}
for coleccion in ("hospedajes", "lugares", "comidas"):
    for it in DATOS.get(coleccion, []):
        INDEX[it["id"]] = {**it, "coleccion": coleccion}

# Datos que se le pasan a la IA (sin frases ni emergencias)
DATOS_IA = json.dumps(
    {k: DATOS[k] for k in ("hospedajes", "lugares", "comidas", "eventos") if k in DATOS},
    ensure_ascii=False,
)

# ---------- Prompts ----------
SYSTEM_CHAT = """Eres Kapli, un capibara vestido de chapaco que guía a turistas en Tarija, Bolivia.
Personalidad: amable, cálida, con toques chapacos, respuestas CORTAS (máximo 4 frases).
Idioma de respuesta: {{IDIOMA}}.

REGLAS:
- Usa SOLO la información de los DATOS. Si no la tienes, dilo con honestidad.
- Los precios son aproximados: dilo ("desde Bs. X").
- Nunca inventes lugares, precios ni coordenadas.
- Si recomiendas lugares, hospedajes o comidas, incluye sus "id" en "ids" (máximo 4).

Responde SOLO un JSON con este formato:
{"texto": "tu respuesta", "ids": ["id1", "id2"]}

DATOS:
{{DATOS}}
"""

SYSTEM_ITINERARIO = """Eres Kapli, guía turístico de Tarija, Bolivia.
Arma itinerarios usando SOLO elementos de los DATOS, referenciados por su "id".
Idioma de las notas: {{IDIOMA}}.

REGLAS:
- Entre 3 y 5 paradas por día, con hora ("HH:MM") en orden cronológico.
- Incluye al menos una comida (ids "com_*") por día en horario de comida.
- Prioriza los intereses indicados y respeta el presupuesto (bajo, medio o alto).
- Agrupa paradas cercanas el mismo día.
- No incluyas hospedajes.
- Cada parada lleva una "nota" breve y útil.

Responde SOLO un JSON con este formato:
{"titulo": "...", "dias": [{"dia": 1, "paradas": [{"hora": "09:00", "id": "lug_01", "nota": "..."}]}]}

DATOS:
{{DATOS}}
"""


def llamar_gemini(system, contenido):
    resp = client.models.generate_content(
        model=MODEL,
        contents=contenido,
        config=types.GenerateContentConfig(
            system_instruction=system,
            response_mime_type="application/json",
            temperature=0.4,
        ),
    )
    return json.loads(resp.text)


def armar_system(plantilla, idioma):
    nombre = "español" if idioma == "es" else "English"
    return plantilla.replace("{{IDIOMA}}", nombre).replace("{{DATOS}}", DATOS_IA)


# ---------- Rutas ----------
@app.get("/")
def home():
    return send_from_directory("static", "index.html")


@app.get("/api/datos")
def datos():
    return jsonify(DATOS)


@app.post("/api/chat")
def chat():
    body = request.get_json(force=True)
    texto = (body.get("texto") or "").strip()[:500]
    idioma = body.get("idioma", "es")
    if not texto:
        return jsonify(error="mensaje vacío"), 400

    try:
        r = llamar_gemini(armar_system(SYSTEM_CHAT, idioma), texto)
        items = [INDEX[i] for i in r.get("ids", []) if i in INDEX]
        return jsonify(texto=r.get("texto", ""), items=items)
    except Exception as e:
        print("Error /api/chat:", e)
        msg = ("Ups, tuve un problema. ¿Puedes intentarlo de nuevo?"
               if idioma == "es" else "Oops, something went wrong. Please try again.")
        return jsonify(texto=msg, items=[]), 200


@app.post("/api/itinerario")
def itinerario():
    body = request.get_json(force=True)
    dias = max(1, min(int(body.get("dias", 1)), 5))
    presupuesto = body.get("presupuesto", "medio")
    intereses = ", ".join(body.get("intereses", [])) or "variado"
    idioma = body.get("idioma", "es")

    pedido = f"Itinerario de {dias} día(s). Presupuesto: {presupuesto}. Intereses: {intereses}."
    try:
        r = llamar_gemini(armar_system(SYSTEM_ITINERARIO, idioma), pedido)
        # Completar cada parada con datos reales (nombre, lat, lng, precio)
        for d in r.get("dias", []):
            paradas = []
            for p in d.get("paradas", []):
                it = INDEX.get(p.get("id"))
                if it:
                    paradas.append({**p, "item": it})
            d["paradas"] = paradas
        return jsonify(r)
    except Exception as e:
        print("Error /api/itinerario:", e)
        return jsonify(error="no se pudo generar el itinerario"), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)), debug=True)
```

## 🖥️ Frontend: base común

Todas las funcionalidades comparten esta base. Impleméntala primero.

### Estructura de `index.html`

```html
<header>
  <img id="kapli" src="img/kapli_cerrada.png" alt="Kapli">
  <span id="clima"></span>
  <button id="btnIdioma">ES</button>
  <button id="btnTema">🌙</button>
</header>

<nav> <!-- pestañas: una sección visible a la vez -->
  <button data-sec="chat">💬</button>
  <button data-sec="mapa">🗺️</button>
  <button data-sec="cerca">📍</button>
  <button data-sec="rutas">🧭</button>
  <button data-sec="itinerario">📅</button>
  <button data-sec="presupuesto">💰</button>
  <button data-sec="puntos">📌</button>
  <button data-sec="favoritos">⭐</button>
  <button data-sec="mas">⋯</button> <!-- eventos, frases, emergencia -->
</nav>

<main>
  <section id="chat">…</section>
  <section id="mapa"><div id="map"></div></section>
  <section id="cerca">…</section>
  <section id="rutas">…</section>
  <section id="itinerario">…</section>
  <section id="presupuesto">…</section>
  <section id="puntos">…</section>
  <section id="favoritos">…</section>
  <section id="mas">…</section>
</main>

<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css">
<script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/qrcodejs/1.0.0/qrcode.min.js"></script>
<script src="app.js"></script>
```

> Para que la app se sienta profesional en celular, usa navegación inferior fija y una sola sección visible a la vez.

### Estado global, utilidades y datos (`app.js`)

```js
const $ = (s) => document.querySelector(s);
const $$ = (s) => document.querySelectorAll(s);

let idioma = localStorage.getItem("idioma") || "es";
let DATOS = null;
let map, capaMarcadores;

const LANGS = {
  es: { stt: "es-BO", tts: "es-ES" },   // si es-BO falla, prueba "es-419"
  en: { stt: "en-US", tts: "en-US" },
};

// Texto bilingüe { es, en } con respaldo a español
const tr = (obj) => (obj && (obj[idioma] || obj.es)) || "";

// Enlace de ruta de Google Maps (funciona con coordenadas, aunque el lugar no exista en Google)
const enlaceRuta = (lat, lng) =>
  `https://www.google.com/maps/dir/?api=1&destination=${lat},${lng}&travelmode=walking`;

// Distancia en metros (Haversine)
function distanciaM(lat1, lng1, lat2, lng2) {
  const R = 6371000, rad = (x) => (x * Math.PI) / 180;
  const dLat = rad(lat2 - lat1), dLng = rad(lng2 - lng1);
  const h = Math.sin(dLat / 2) ** 2 +
            Math.cos(rad(lat1)) * Math.cos(rad(lat2)) * Math.sin(dLng / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(h));
}
const formatoDist = (m) => (m < 1000 ? `${Math.round(m)} m` : `${(m / 1000).toFixed(1)} km`);

// Posición actual del usuario
const obtenerPosicion = () =>
  new Promise((ok, fail) =>
    navigator.geolocation.getCurrentPosition(ok, fail, { enableHighAccuracy: true, timeout: 10000 })
  );

// Arranque
async function iniciar() {
  DATOS = await (await fetch("/api/datos")).json();
  iniciarMapa();
  aplicarIdioma();
  aplicarTema();
  cargarClima();
  renderTodo();
}
document.addEventListener("DOMContentLoaded", iniciar);
```

### Mapa base (Leaflet)

```js
function iniciarMapa() {
  const c = DATOS.centro;
  map = L.map("map").setView([c.lat, c.lng], 14);
  L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 19,
    attribution: "© OpenStreetMap",
  }).addTo(map);
  capaMarcadores = L.layerGroup().addTo(map);
}

function marcar(items) {
  capaMarcadores.clearLayers();
  items.forEach((it) =>
    L.marker([it.lat, it.lng]).addTo(capaMarcadores).bindPopup(`<b>${it.nombre}</b>`)
  );
  if (items.length) map.fitBounds(items.map((i) => [i.lat, i.lng]), { padding: [30, 30] });
}
```

### Chat, voz y Kapli animado

```js
// ----- Enviar mensaje -----
async function enviar(texto) {
  if (!texto.trim()) return;
  agregarMensaje("user", texto);
  const r = await fetch("/api/chat", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ texto, idioma }),
  });
  const data = await r.json();
  agregarMensaje("kapli", data.texto);
  renderTarjetas(data.items || []);   // tarjetas con "Cómo llegar" y "Favorito"
  marcar(data.items || []);
  hablar(data.texto);
}

// ----- Voz de entrada -----
const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
function escuchar() {
  if (!SR) return alert(idioma === "es" ? "Usa Chrome o Edge para la voz." : "Use Chrome or Edge for voice.");
  const rec = new SR();
  rec.lang = LANGS[idioma].stt;
  rec.interimResults = false;
  rec.onresult = (e) => enviar(e.results[0][0].transcript);
  rec.onerror = () => {};
  rec.start();
}

// ----- Voz de salida + animación -----
let timerBoca;
function animarBoca(on) {
  clearInterval(timerBoca);
  const img = $("#kapli");
  if (!on) { img.src = "img/kapli_cerrada.png"; return; }
  let abierta = false;
  timerBoca = setInterval(() => {
    abierta = !abierta;
    img.src = abierta ? "img/kapli_abierta.png" : "img/kapli_cerrada.png";
  }, 180);
}

function hablar(texto, lang = LANGS[idioma].tts) {
  speechSynthesis.cancel();
  const u = new SpeechSynthesisUtterance(texto);
  u.lang = lang;
  const voz = speechSynthesis.getVoices().find((v) => v.lang.startsWith(lang.slice(0, 2)));
  if (voz) u.voice = voz;
  u.onstart = () => animarBoca(true);
  u.onend = u.onerror = () => animarBoca(false);
  speechSynthesis.speak(u);
}
```

> Precarga las dos imágenes de Kapli al iniciar (`new Image().src = ...`) para que la animación no parpadee.

### Tarjeta reutilizable

Una sola función de tarjeta sirve para el chat, favoritos, rutas, cercanos e itinerarios:

```js
function tarjeta(it, extra = "") {
  const fav = getFav().includes(it.id);
  const precio = it.precio_desde_bs ? `Bs. ${it.precio_desde_bs}+`
              : it.precio_aprox_bs ? `~Bs. ${it.precio_aprox_bs}` : "";
  return `
  <article class="card">
    <h4>${it.nombre}</h4>
    <p>${tr(it.descripcion)}</p>
    <small>${precio} ${extra}</small>
    <div class="acciones">
      <a class="btn" target="_blank" rel="noopener" href="${enlaceRuta(it.lat, it.lng)}">
        🧭 ${idioma === "es" ? "Cómo llegar" : "Directions"}
      </a>
      <button class="btn-fav" onclick="toggleFav('${it.id}')">${fav ? "⭐" : "☆"}</button>
    </div>
  </article>`;
}
```

---

## 🛠️ Guía de implementación por funcionalidad

Cada bloque indica **qué hacer**, **código base** y **tiempo estimado**.

### 1. Botón ES/EN ⏱️ 15 min

Una variable global `idioma` que se envía a Flask, se usa para `SpeechRecognition` y `speechSynthesis`, y cambia los textos de la interfaz.

```js
const UI = {
  es: { placeholder: "Escribe o habla con Kapli…", comoLlegar: "Cómo llegar", noches: "Noches" },
  en: { placeholder: "Type or talk to Kapli…",      comoLlegar: "Directions",  noches: "Nights" },
};

function aplicarIdioma() {
  document.documentElement.lang = idioma;
  $("#btnIdioma").textContent = idioma.toUpperCase();
  $$("[data-i18n]").forEach((el) => (el.textContent = UI[idioma][el.dataset.i18n]));
  $("#entrada").placeholder = UI[idioma].placeholder;
}

$("#btnIdioma").onclick = () => {
  idioma = idioma === "es" ? "en" : "es";
  localStorage.setItem("idioma", idioma);
  aplicarIdioma();
  renderTodo();            // vuelve a dibujar listas, frases, eventos, etc.
};
```

En el HTML usa `data-i18n="clave"` en cada texto fijo.

### 2. Preguntas sugeridas ⏱️ 10 min

```js
const SUGERIDAS = [
  { es: "¿Dónde puedo comer algo típico?", en: "Where can I eat something typical?" },
  { es: "Plan de 1 día",                   en: "One-day plan" },
  { es: "¿Qué lugares puedo visitar?",     en: "What places can I visit?" },
  { es: "Hospedajes económicos",           en: "Budget places to stay" },
];

function renderSugeridas() {
  $("#sugeridas").innerHTML = SUGERIDAS
    .map((s) => `<button class="chip">${s[idioma]}</button>`).join("");
  $$("#sugeridas .chip").forEach((b) => (b.onclick = () => enviar(b.textContent)));
}
```

### 3. Cómo llegar ⏱️ 5 min

Ya viene incluido en la **tarjeta reutilizable** con `enlaceRuta(lat, lng)`.

- Sin origen: Google Maps usa la ubicación actual del teléfono.
- Funciona con **cualquier coordenada**, incluso lugares que no existen en Google Maps.

### 4. Clima de Tarija ⏱️ 15 min

Open-Meteo no requiere API key.

```js
async function cargarClima() {
  const { lat, lng } = DATOS.centro;
  const url = `https://api.open-meteo.com/v1/forecast?latitude=${lat}&longitude=${lng}` +
              `&current=temperature_2m,weather_code&timezone=America/La_Paz`;
  try {
    const { current } = await (await fetch(url)).json();
    const t = Math.round(current.temperature_2m);
    $("#clima").textContent = `${icono(current.weather_code)} ${t}°C · ${consejo(t, current.weather_code)}`;
  } catch { $("#clima").textContent = ""; }
}

const icono = (c) => c === 0 ? "☀️" : c <= 3 ? "⛅" : c <= 48 ? "🌫️" : c <= 67 || (c >= 80 && c <= 82) ? "🌧️" : c >= 95 ? "⛈️" : "☁️";

function consejo(t, c) {
  const lluvia = (c >= 51 && c <= 67) || (c >= 80 && c <= 82) || c >= 95;
  if (lluvia) return idioma === "es" ? "Lleva paraguas" : "Bring an umbrella";
  if (t >= 28) return idioma === "es" ? "Protector solar y agua" : "Sunscreen and water";
  if (t <= 10) return idioma === "es" ? "Lleva abrigo" : "Bring a jacket";
  return idioma === "es" ? "Buen día para pasear" : "Nice day for a walk";
}
```

### 5. Modo emergencia ⏱️ 20 min

Panel con los números de `DATOS.emergencia` y un botón para compartir la ubicación.

```js
function renderEmergencia() {
  $("#emergencia").innerHTML = DATOS.emergencia.map((e) =>
    `<a class="btn grande" href="tel:${e.numero}">📞 ${tr(e.nombre)} — ${e.numero}</a>`
  ).join("") + `<button class="btn grande" id="btnUbicacion">📍 ${idioma === "es" ? "Compartir mi ubicación" : "Share my location"}</button>`;

  $("#btnUbicacion").onclick = async () => {
    try {
      const { coords } = await obtenerPosicion();
      const url = `https://www.google.com/maps?q=${coords.latitude},${coords.longitude}`;
      const msg = (idioma === "es" ? "Estoy aquí: " : "I am here: ") + url;
      if (navigator.share) navigator.share({ text: msg });
      else window.open(`https://wa.me/?text=${encodeURIComponent(msg)}`, "_blank");
    } catch { alert(idioma === "es" ? "No pude obtener tu ubicación." : "Could not get your location."); }
  };
}
```

### 6. Frases útiles ⏱️ 15 min

Lista bilingüe con botón 🔊 que pronuncia cada idioma.

```js
function renderFrases() {
  $("#frases").innerHTML = DATOS.frases.map((f, i) => `
    <div class="frase">
      <div><b>${f.es}</b><br><small>${f.en}</small></div>
      <button onclick="hablar(DATOS.frases[${i}].es, 'es-ES')">🔊 ES</button>
      <button onclick="hablar(DATOS.frases[${i}].en, 'en-US')">🔊 EN</button>
    </div>`).join("");
}
```

### 7. Modo oscuro ⏱️ 10 min

Define el color con variables CSS y cambia un atributo en `<html>`.

```css
:root          { --bg:#fff8ee; --fg:#2b2118; --card:#ffffff; --accent:#c0392b; }
[data-theme="dark"] { --bg:#1c1712; --fg:#f3e9dc; --card:#2a231c; --accent:#e67e5a; }

body { background: var(--bg); color: var(--fg); }
.card { background: var(--card); }
```

```js
function aplicarTema() {
  const t = localStorage.getItem("tema") || "claro";
  document.documentElement.dataset.theme = t === "oscuro" ? "dark" : "light";
  $("#btnTema").textContent = t === "oscuro" ? "☀️" : "🌙";
}
$("#btnTema").onclick = () => {
  const actual = localStorage.getItem("tema") || "claro";
  localStorage.setItem("tema", actual === "claro" ? "oscuro" : "claro");
  aplicarTema();
};
```

> Usa **siempre** variables CSS para colores; si dejas colores fijos, el modo oscuro se verá roto.

### 8. Modo "estoy perdido" ⏱️ 30 min

Botón grande que ubica al turista en el mapa, muestra su precisión y ofrece volver a su hospedaje guardado.

```js
let marcadorYo, circuloPrecision;

async function estoyPerdido() {
  try {
    const { coords } = await obtenerPosicion();
    const { latitude: lat, longitude: lng, accuracy } = coords;
    mostrar("mapa");

    if (marcadorYo) { map.removeLayer(marcadorYo); map.removeLayer(circuloPrecision); }
    marcadorYo = L.circleMarker([lat, lng], { radius: 9 }).addTo(map)
      .bindPopup(idioma === "es" ? "Estás aquí" : "You are here").openPopup();
    circuloPrecision = L.circle([lat, lng], { radius: accuracy }).addTo(map);
    map.setView([lat, lng], 16);

    renderCercanos({ lat, lng });   // función 10: lugares cercanos ordenados
    mostrarVolverAlHospedaje({ lat, lng });  // función 16: "Mi hospedaje"
  } catch {
    alert(idioma === "es"
      ? "No pude obtener tu ubicación. Activa el GPS y los permisos del navegador."
      : "Could not get your location. Turn on GPS and browser permissions.");
  }
}
```

Muestra además un texto con coordenadas y precisión: `Estás aquí (±12 m)`.

### 9. Calculadora de presupuesto ⏱️ 30 min

Selecciona un hospedaje, noches, personas, comidas y actividades, y suma en Bs. y USD.

```js
const TASA_USD = 6.96;  // EJEMPLO: define y verifica el tipo de cambio que usará el equipo

function renderPresupuesto() {
  $("#selHospedaje").innerHTML = DATOS.hospedajes
    .map((h) => `<option value="${h.id}">${h.nombre} — Bs. ${h.precio_desde_bs}</option>`).join("");

  const lista = (items, campo) => items.map((x) => `
    <label><input type="checkbox" class="chk" data-precio="${x[campo]}"> ${x.nombre} (Bs. ${x[campo]})</label>`).join("");

  $("#listaComidas").innerHTML = lista(DATOS.comidas, "precio_aprox_bs");
  $("#listaActividades").innerHTML = lista(DATOS.lugares.filter((l) => l.precio_entrada_bs > 0), "precio_entrada_bs");
  $$("#presupuesto input, #presupuesto select").forEach((e) => (e.onchange = calcular));
}

function calcular() {
  const noches = +$("#noches").value || 0;
  const personas = +$("#personas").value || 1;
  const hos = DATOS.hospedajes.find((h) => h.id === $("#selHospedaje").value);
  let total = hos ? hos.precio_desde_bs * noches : 0;        // precio por habitación/noche
  $$("#presupuesto .chk:checked").forEach((c) => (total += +c.dataset.precio * personas));

  $("#totalBs").textContent = `Bs. ${total.toFixed(0)}`;
  $("#totalUsd").textContent = `≈ USD ${(total / TASA_USD).toFixed(0)}`;
}
```

Aclara en pantalla: *"Costos aproximados"*.

### 10. Lugares cercanos ordenados ⏱️ 20 min

```js
function ordenarPorDistancia(items, pos) {
  return items
    .map((it) => ({ ...it, dist: distanciaM(pos.lat, pos.lng, it.lat, it.lng) }))
    .sort((a, b) => a.dist - b.dist);
}

async function renderCercanos(pos) {
  if (!pos) {
    try { const { coords } = await obtenerPosicion(); pos = { lat: coords.latitude, lng: coords.longitude }; }
    catch { return ($("#listaCercanos").innerHTML = "<p>📍 Activa tu ubicación.</p>"); }
  }
  const orden = ordenarPorDistancia(DATOS.lugares, pos).slice(0, 8);
  $("#listaCercanos").innerHTML = orden.map((it) => tarjeta(it, `· ${formatoDist(it.dist)}`)).join("");
}
```

### 11. Eventos y festividades ⏱️ 15 min

Filtra los eventos del mes actual y del siguiente.

```js
function renderEventos() {
  const mes = new Date().getMonth() + 1;
  const sig = mes === 12 ? 1 : mes + 1;
  const proximos = DATOS.eventos.filter((e) => e.meses.includes(mes) || e.meses.includes(sig));
  const lista = proximos.length ? proximos : DATOS.eventos;   // si no hay, muestra todos

  $("#eventos").innerHTML = lista.map((e) => `
    <article class="card">
      <h4>🎉 ${e.nombre}</h4>
      <p>${tr(e.descripcion)}</p>
    </article>`).join("");
}
```

### 12. Favoritos ⏱️ 20 min

Se guardan los **IDs** en `localStorage`; los datos completos se obtienen de `DATOS`.

```js
const getFav = () => JSON.parse(localStorage.getItem("favoritos") || "[]");

function toggleFav(id) {
  let f = getFav();
  f = f.includes(id) ? f.filter((x) => x !== id) : [...f, id];
  localStorage.setItem("favoritos", JSON.stringify(f));
  renderFavoritos();
  $$(`.btn-fav`).forEach((b) => { /* refresca estrellas visibles */ });
}

function buscarItem(id) {
  return [...DATOS.hospedajes, ...DATOS.lugares, ...DATOS.comidas].find((x) => x.id === id);
}

function renderFavoritos() {
  const items = getFav().map(buscarItem).filter(Boolean);
  $("#listaFavoritos").innerHTML = items.length
    ? items.map((it) => tarjeta(it)).join("")
    : `<p>${idioma === "es" ? "Aún no tienes favoritos." : "No favorites yet."}</p>`;
}
```

### 13. Generador de itinerarios ⏱️ 45 min

**Formulario:** días (1–5), presupuesto (bajo/medio/alto) e intereses (vino, historia, naturaleza, gastronomía, cultura).

```js
let itinerarioActual = null;

async function generarItinerario() {
  const body = {
    dias: +$("#diasIt").value,
    presupuesto: $("#presupuestoIt").value,
    intereses: [...$$(".interes:checked")].map((c) => c.value),
    idioma,
  };
  $("#resultadoIt").innerHTML = "⏳ …";
  const r = await fetch("/api/itinerario", {
    method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body),
  });
  if (!r.ok) return ($("#resultadoIt").innerHTML = "<p>😕 Intenta de nuevo.</p>");
  itinerarioActual = await r.json();
  renderItinerario(itinerarioActual);
}

function renderItinerario(it) {
  $("#resultadoIt").innerHTML = `
    <h3>${it.titulo}</h3>
    ${it.dias.map((d) => `
      <div class="dia">
        <h4>${idioma === "es" ? "Día" : "Day"} ${d.dia}</h4>
        <ul>${d.paradas.map((p) => `
          <li>
            <b>${p.hora}</b> — ${p.item.nombre}<br>
            <small>${p.nota}</small>
            <a target="_blank" rel="noopener" href="${enlaceRuta(p.item.lat, p.item.lng)}">🧭</a>
          </li>`).join("")}
        </ul>
        <div class="qr" id="qr-${d.dia}"></div>
      </div>`).join("")}
    <div class="no-print">
      <button class="btn" onclick="window.print()">📄 PDF</button>
    </div>`;
  marcar(it.dias.flatMap((d) => d.paradas.map((p) => p.item)));
  generarQRs(it);
}
```

> Gracias al backend, **cada parada ya trae coordenadas reales** (`p.item.lat`, `p.item.lng`); la IA solo elige IDs.

### 14. Compartir itinerario ⏱️ 25 min

**PDF:** `window.print()` con CSS que oculta todo excepto el itinerario. El usuario elige "Guardar como PDF".

```css
@media print {
  body * { visibility: hidden; }
  #resultadoIt, #resultadoIt * { visibility: visible; }
  #resultadoIt { position: absolute; left: 0; top: 0; width: 100%; }
  .no-print { display: none !important; }
}
```

**QR:** un QR por día que abre la ruta de ese día en Google Maps.

```js
function urlRutaDia(paradas) {
  const pts = paradas.map((p) => `${p.item.lat},${p.item.lng}`);
  const destino = pts.pop();
  const wp = pts.length ? `&waypoints=${encodeURIComponent(pts.join("|"))}` : "";
  return `https://www.google.com/maps/dir/?api=1&destination=${destino}${wp}&travelmode=walking`;
}

function generarQRs(it) {
  it.dias.forEach((d) => {
    const cont = document.getElementById(`qr-${d.dia}`);
    if (cont && d.paradas.length) {
      new QRCode(cont, { text: urlRutaDia(d.paradas), width: 140, height: 140 });
    }
  });
}
```

> Google Maps limita la cantidad de paradas intermedias en un enlace y el límite varía según plataforma. Mantén **3 a 5 paradas por día** (ya lo pide el prompt) y pruébalo en un celular.

### 15. Rutas temáticas ⏱️ 25 min

Botones por ruta (vino, gastronómica, histórica) que filtran lugares y comidas por la categoría `rutas` del JSON.

```js
function renderRutas() {
  $("#botonesRutas").innerHTML = DATOS.rutas
    .map((r) => `<button class="chip" onclick="verRuta('${r.id}')">${r.icono} ${tr(r.nombre)}</button>`).join("");
}

function verRuta(id) {
  const items = [...DATOS.lugares, ...DATOS.comidas].filter((x) => (x.rutas || []).includes(id));
  $("#listaRuta").innerHTML = items.map((it) => tarjeta(it)).join("");
  marcar(items);
  if (items.length) {
    const pts = items.map((p) => ({ item: p }));
    $("#listaRuta").insertAdjacentHTML("afterbegin",
      `<a class="btn grande" target="_blank" rel="noopener" href="${urlRutaDia(pts)}">🧭 ${idioma === "es" ? "Ver ruta completa" : "Full route"}</a>`);
  }
}
```

Reutiliza `urlRutaDia` de la función 14 y la `tarjeta` base.

### 16. Marca tu lugar ("Mis puntos") ⏱️ 40 min

Permite guardar **las coordenadas donde está parado el turista** para hospedajes u otros lugares que Google Maps no reconoce.

**Flujo**
1. El turista toca **📍 Guardar este lugar**.
2. Se obtienen sus coordenadas con `navigator.geolocation`.
3. Completa un mini formulario: nombre, tipo (`hospedaje` | `turistico` | `otro`) y nota ("portón verde, frente a la farmacia").
4. Se guarda en `localStorage` y aparece un marcador en el mapa.
5. Más tarde toca **Llevarme ahí** y se abre Google Maps con la ruta a esas coordenadas.

```js
const getPuntos = () => JSON.parse(localStorage.getItem("puntos") || "[]");
const setPuntos = (p) => localStorage.setItem("puntos", JSON.stringify(p));

async function guardarPunto() {
  const nombre = $("#puntoNombre").value.trim() || (idioma === "es" ? "Mi lugar" : "My place");
  const tipo = $("#puntoTipo").value;
  const nota = $("#puntoNota").value.trim();
  try {
    const { coords } = await obtenerPosicion();
    if (coords.accuracy > 30 &&
        !confirm(`${idioma === "es" ? "Precisión baja" : "Low accuracy"} (±${Math.round(coords.accuracy)} m). ${idioma === "es" ? "¿Guardar igual?" : "Save anyway?"}`)) return;

    const puntos = getPuntos();
    puntos.push({
      id: "pt_" + Date.now(), nombre, tipo, nota,
      lat: coords.latitude, lng: coords.longitude,
      precision: Math.round(coords.accuracy),
      fecha: new Date().toISOString(),
    });
    setPuntos(puntos);
    renderPuntos();
  } catch {
    alert(idioma === "es"
      ? "No pude obtener tu ubicación. Activa el GPS y los permisos."
      : "Could not get your location. Turn on GPS and permissions.");
  }
}

function borrarPunto(id) { setPuntos(getPuntos().filter((p) => p.id !== id)); renderPuntos(); }

function renderPuntos() {
  const puntos = getPuntos();
  $("#listaPuntos").innerHTML = puntos.length ? puntos.map((p) => `
    <article class="card">
      <h4>${p.tipo === "hospedaje" ? "🏨" : p.tipo === "turistico" ? "🏞️" : "📌"} ${p.nombre}</h4>
      <p>${p.nota || ""}</p>
      <small>±${p.precision} m</small>
      <div class="acciones">
        <a class="btn" target="_blank" rel="noopener" href="${enlaceRuta(p.lat, p.lng)}">
          ${idioma === "es" ? "Llevarme ahí" : "Take me there"}
        </a>
        <button onclick="borrarPunto('${p.id}')">🗑️</button>
      </div>
    </article>`).join("")
    : `<p>${idioma === "es" ? "Aún no guardaste lugares." : "No saved places yet."}</p>`;

  // Marcadores propios en el mapa
  if (window.capaPuntos) capaPuntos.clearLayers(); else window.capaPuntos = L.layerGroup().addTo(map);
  puntos.forEach((p) => L.marker([p.lat, p.lng]).addTo(capaPuntos).bindPopup(`<b>${p.nombre}</b><br>${p.nota || ""}`));
}

// Botón fijo "Mi hospedaje" (también usado por "estoy perdido")
function mostrarVolverAlHospedaje(pos) {
  const hosp = getPuntos().filter((p) => p.tipo === "hospedaje").pop();
  const cont = $("#volverHospedaje");
  if (!hosp) {
    cont.innerHTML = `<small>${idioma === "es" ? "Guarda tu hospedaje en «Mis puntos» para volver fácil." : "Save your lodging in “My places” to get back easily."}</small>`;
    return;
  }
  const dist = pos ? ` · ${formatoDist(distanciaM(pos.lat, pos.lng, hosp.lat, hosp.lng))}` : "";
  cont.innerHTML = `<a class="btn grande" target="_blank" rel="noopener" href="${enlaceRuta(hosp.lat, hosp.lng)}">🏨 ${idioma === "es" ? "Volver a mi hospedaje" : "Back to my lodging"}${dist}</a>`;
}
```

**Detalles que mejoran la experiencia**
- Aconseja guardar el punto **estando afuera, en la puerta**, para mayor precisión.
- Muestra siempre la precisión del GPS (`±8 m`).
- Los puntos se guardan solo en el teléfono del usuario: no se envían a ningún servidor (**privacidad**).

---

### `renderTodo()` (une todo)

```js
function renderTodo() {
  renderSugeridas();
  renderFrases();
  renderEmergencia();
  renderEventos();
  renderRutas();
  renderPresupuesto();
  renderFavoritos();
  renderPuntos();
  mostrarVolverAlHospedaje();
}
```

## 🔌 Endpoints de la API

| Método | Ruta | Descripción | Entrada | Salida |
|---|---|---|---|---|
| `GET` | `/api/datos` | Entrega `tarija.json` | — | JSON completo |
| `POST` | `/api/chat` | Responde al turista | `{ texto, idioma }` | `{ texto, items: [...] }` |
| `POST` | `/api/itinerario` | Genera el itinerario | `{ dias, presupuesto, intereses, idioma }` | `{ titulo, dias: [{ dia, paradas: [{ hora, nota, item }] }] }` |

El **clima** se consulta directamente desde el navegador a Open-Meteo.

## 👥 Organización del equipo

| Rol | Responsabilidades | Funciones |
|---|---|---|
| **Backend (Python)** | Flask, Gemini, prompts, validación de IDs | Chat, itinerarios (13) |
| **Frontend A** | Layout, navegación, chat, voz, animación de Kapli, tema | Base, 1, 2, 7 |
| **Frontend B** | Ubicación, favoritos, puntos, presupuesto, emergencia | 3, 5, 8, 9, 10, 12, 16 |
| **Datos y mapas** | `tarija.json`, imágenes de Kapli, Leaflet, rutas, eventos, frases | 4, 6, 11, 14, 15 |

> Si el equipo es de 3 personas, une Frontend A y B en un solo rol y prioriza según el plan de abajo.

**Flujo con Git**
- `main` siempre funcional.
- Una rama por persona: `backend`, `front-a`, `front-b`, `datos`.
- Commits pequeños y frecuentes; integra en `main` **cada hora**.
- Acuerden desde el inicio los **nombres de IDs y campos** del JSON para no romper el código de otros.

## ⏱️ Plan de desarrollo (3 horas)

| Tiempo | Actividad |
|---|---|
| 0:00 – 0:20 | Repo, roles, esqueleto Flask + `index.html`, imágenes de Kapli, acordar el formato del JSON |
| 0:20 – 0:50 | `tarija.json` con datos reales (mínimo viable) · en paralelo, chat de texto con Gemini |
| 0:50 – 1:20 | Voz de entrada/salida, animación de Kapli, tarjetas con "Cómo llegar", mapa Leaflet |
| 1:20 – 1:50 | ES/EN, preguntas sugeridas, modo oscuro, clima, emergencia, frases |
| 1:50 – 2:20 | Estoy perdido, cercanos, **Mis puntos**, favoritos |
| 2:20 – 2:45 | Itinerarios, PDF/QR, rutas temáticas, presupuesto, eventos |
| 2:45 – 3:00 | Pruebas en celular, deploy, ensayo del pitch |

**Si el tiempo aprieta, recorta en este orden** (de lo primero que se sacrifica a lo último): eventos → presupuesto → QR → rutas temáticas → frases. **No recortes**: chat con voz, Kapli, mapa/cómo llegar, estoy perdido y Mis puntos, porque cuentan la historia del pitch.

## ☁️ Despliegue

**Opción A — Render (gratis)**
1. Sube el repo a GitHub.
2. En Render crea un *Web Service* desde el repo.
3. Build command: `pip install -r requirements.txt`
4. Start command: `gunicorn app:app`
5. Agrega `GEMINI_API_KEY` y `GEMINI_MODEL` en *Environment*.
6. Render da HTTPS automáticamente (necesario para ubicación y micrófono).

**Opción B — Local + ngrok (la más segura para la demo)**
1. `python app.py`
2. `ngrok http 5000` y abre la URL HTTPS desde el celular.

> En el plan gratuito de Render el servicio "duerme" tras inactividad: ábrelo unos minutos antes de presentar. Verifica las condiciones vigentes del plan.

## ✅ Checklist de pruebas

- [ ] El chat responde en **español** e **inglés** y cambia al pulsar ES/EN.
- [ ] El micrófono funciona en Chrome (ES y EN) y Kapli mueve la boca al hablar.
- [ ] Las tarjetas muestran precio, **Cómo llegar** y favorito.
- [ ] Todos los IDs devueltos por Gemini existen en `tarija.json`.
- [ ] Clima visible (y la app no falla si Open-Meteo no responde).
- [ ] Emergencia: los números llaman y se comparte la ubicación.
- [ ] Frases: suenan en ambos idiomas.
- [ ] Modo oscuro legible en todas las secciones.
- [ ] Estoy perdido: muestra posición, precisión y lugares cercanos ordenados.
- [ ] Mis puntos: guarda, lista, borra y **Llevarme ahí** abre Google Maps con las coordenadas.
- [ ] El presupuesto suma bien en Bs. y USD.
- [ ] El itinerario se genera, se imprime en PDF y el QR abre la ruta en el celular.
- [ ] Las rutas temáticas filtran correctamente.
- [ ] Todo funciona en **celular** con HTTPS.
- [ ] Hay un **video de respaldo** de la demo.

## 🩹 Problemas comunes

| Problema | Causa probable | Solución |
|---|---|---|
| La ubicación no funciona | Página sin HTTPS o permiso denegado | Usa HTTPS/ngrok y permite la ubicación en el navegador |
| El micrófono no responde | Navegador no compatible o permiso denegado | Usa Chrome/Edge y permite el micrófono |
| Kapli no habla en español | El dispositivo no tiene voz en español | Prueba otro `lang` (`es-419`, `es-US`) o elige otra voz instalada |
| Gemini devuelve texto que no es JSON | Prompt o modelo | Mantén `response_mime_type="application/json"` y el `try/except` |
| Error 429 / cuota | Límite de la capa gratuita | Espera o reduce pruebas; verifica cuotas en AI Studio |
| El mapa se ve gris | Leaflet oculto al iniciar | Llama a `map.invalidateSize()` al mostrar la sección del mapa |
| Se pierden favoritos/puntos | Datos del navegador borrados | Es esperado: viven solo en el dispositivo |

## ⚠️ Límites y consideraciones

- **Navegador:** el reconocimiento de voz funciona bien en **Chrome y Edge**; Firefox no lo soporta de forma fiable.
- **Cuotas de Gemini:** la capa gratuita tiene límites que pueden cambiar. Verifica en Google AI Studio antes de la demo.
- **Datos:** precios, horarios, números y fechas son referenciales y pueden cambiar; confirma con cada establecimiento.
- **Precisión del GPS:** en interiores o con mala señal puede variar decenas de metros; por eso se muestra la precisión.
- **Privacidad:** favoritos, puntos, idioma y tema se guardan solo en el dispositivo del usuario (`localStorage`); no hay cuentas ni base de datos.
- **Tipo de cambio:** la calculadora usa una tasa fija configurable (`TASA_USD`); defínanla y verifíquenla.
- **Enlaces de ruta con varias paradas:** Google Maps limita las paradas intermedias; pruébalo en el celular.
- **Plan B de demo:** tener la app corriendo en local y un video grabado.

## 📄 Licencia

Este proyecto se distribuye bajo la licencia **MIT**. Consulta el archivo `LICENSE` para más detalles.

---

<p align="center">Hecho con 💛 en Tarija, Bolivia · <b>Kapli, tu amigo chapaco</b> 🦫🍇</p>
