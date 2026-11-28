import os
import json
import time
from datetime import datetime
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
import requests
from google import genai
from google.genai import types

load_dotenv()

app = Flask(__name__, static_folder="static", static_url_path="")
CORS(app)

# Constante de tipo de cambio
TASA_USD = 6.96  # verificar

MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

# ---------- Clima (Open-Meteo) ----------
OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"
OPEN_METEO_PARAMS = {
    "latitude": -21.534,
    "longitude": -64.734,
    "current": "temperature_2m,weather_code",
    "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max,weather_code",
    "timezone": "America/La_Paz",
    "forecast_days": 3,
}

CACHE_CLIMA = {
    "timestamp": 0.0,
    "datos": None,
}
CACHE_DURACION_SEGUNDOS = 30 * 60  # 30 minutos

# Tabla de códigos WMO (Open-Meteo) a texto ES / EN (despejado, nublado, lluvia, tormenta)
TABLA_WEATHER_CODES = {
    0: {"es": "despejado", "en": "clear"},
    1: {"es": "mayormente despejado", "en": "mainly clear"},
    2: {"es": "parcialmente nublado", "en": "partly cloudy"},
    3: {"es": "nublado", "en": "overcast"},
    45: {"es": "niebla", "en": "fog"},
    48: {"es": "niebla", "en": "fog"},
    51: {"es": "llovizna", "en": "drizzle"},
    53: {"es": "llovizna", "en": "drizzle"},
    55: {"es": "llovizna", "en": "drizzle"},
    56: {"es": "llovizna", "en": "drizzle"},
    57: {"es": "llovizna", "en": "drizzle"},
    61: {"es": "lluvia", "en": "rain"},
    63: {"es": "lluvia", "en": "rain"},
    65: {"es": "lluvia", "en": "rain"},
    66: {"es": "lluvia", "en": "rain"},
    67: {"es": "lluvia", "en": "rain"},
    71: {"es": "nieve", "en": "snow"},
    73: {"es": "nieve", "en": "snow"},
    75: {"es": "nieve", "en": "snow"},
    77: {"es": "nieve", "en": "snow"},
    80: {"es": "lluvia", "en": "rain"},
    81: {"es": "lluvia", "en": "rain"},
    82: {"es": "lluvia", "en": "rain"},
    85: {"es": "nieve", "en": "snow"},
    86: {"es": "nieve", "en": "snow"},
    95: {"es": "tormenta", "en": "thunderstorm"},
    96: {"es": "tormenta con granizo", "en": "thunderstorm with hail"},
    99: {"es": "tormenta", "en": "heavy thunderstorm"},
}


def traducir_weather_code(codigo, idioma="es"):
    if codigo in TABLA_WEATHER_CODES:
        return TABLA_WEATHER_CODES[codigo].get(idioma, TABLA_WEATHER_CODES[codigo]["es"])
    if isinstance(codigo, (int, float)):
        if codigo < 2:
            return "despejado" if idioma == "es" else "clear"
        elif codigo < 50:
            return "nublado" if idioma == "es" else "cloudy"
        elif codigo < 90:
            return "lluvia" if idioma == "es" else "rain"
        else:
            return "tormenta" if idioma == "es" else "thunderstorm"
    return "desconocido" if idioma == "es" else "unknown"


def obtener_clima():
    global CACHE_CLIMA
    ahora = time.time()
    if CACHE_CLIMA["datos"] is not None and (ahora - CACHE_CLIMA["timestamp"]) < CACHE_DURACION_SEGUNDOS:
        return CACHE_CLIMA["datos"]

    try:
        resp = requests.get(
            OPEN_METEO_URL,
            params=OPEN_METEO_PARAMS,
            timeout=3,
        )
        if resp.status_code == 200:
            datos = resp.json()
            CACHE_CLIMA["datos"] = datos
            CACHE_CLIMA["timestamp"] = ahora
            return datos
    except Exception as e:
        print(f"Aviso: error al consultar Open-Meteo ({type(e).__name__}), usando último dato guardado o None")

    return CACHE_CLIMA.get("datos")


def formatear_resumen_clima(datos_clima, idioma="es"):
    if not datos_clima or not isinstance(datos_clima, dict):
        if idioma == "es":
            return (
                "Clima actual en Tarija: datos no disponibles en tiempo real.\n"
                "Pronóstico 3 días: sin reporte de temperatura ni probabilidad de lluvia.\n"
                "Aviso al turista: no se pudo obtener información meteorológica actualizada."
            )
        else:
            return (
                "Current weather in Tarija: real-time data not available.\n"
                "3-day forecast: no temperature or rain probability report.\n"
                "Notice to tourist: updated meteorological info could not be fetched."
            )

    current = datos_clima.get("current", {})
    daily = datos_clima.get("daily", {})

    temp_actual = current.get("temperature_2m", "N/D")
    code_actual = current.get("weather_code")
    cond_actual = traducir_weather_code(code_actual, idioma)

    t_max_list = daily.get("temperature_2m_max", [])
    t_min_list = daily.get("temperature_2m_min", [])
    prob_list = daily.get("precipitation_probability_max", [])
    codes_list = daily.get("weather_code", [])

    t_max_hoy = t_max_list[0] if t_max_list else "N/D"
    t_min_hoy = t_min_list[0] if t_min_list else "N/D"
    prob_hoy = prob_list[0] if prob_list else 0
    code_hoy = codes_list[0] if codes_list else None
    cond_hoy = traducir_weather_code(code_hoy, idioma)

    valid_probs = [p for p in prob_list if isinstance(p, (int, float))]
    max_prob_3d = max(valid_probs) if valid_probs else prob_hoy
    valid_max_t = [t for t in t_max_list if isinstance(t, (int, float))]
    max_t_3d = max(valid_max_t) if valid_max_t else t_max_hoy

    if idioma == "es":
        linea1 = f"Clima actual: {temp_actual}°C, {cond_actual} en Tarija."
        linea2 = f"Hoy: mín {t_min_hoy}°C, máx {t_max_hoy}°C, prob. precipitación {prob_hoy}%, condición: {cond_hoy}."
        linea3 = f"Pronóstico a 3 días: máx hasta {max_t_3d}°C, probabilidad máxima de lluvia {max_prob_3d}%."
    else:
        linea1 = f"Current weather: {temp_actual}°C, {cond_actual} in Tarija."
        linea2 = f"Today: min {t_min_hoy}°C, max {t_max_hoy}°C, rain prob. {prob_hoy}%, condition: {cond_hoy}."
        linea3 = f"3-day forecast: max up to {max_t_3d}°C, maximum rain probability {max_prob_3d}%."

    return f"{linea1}\n{linea2}\n{linea3}"


# ---------- Datos ----------
def cargar_datos():
    ruta = os.path.join(os.path.dirname(__file__), "tarija.json")
    with open(ruta, "r", encoding="utf-8") as f:
        return json.load(f)


DATOS = cargar_datos()

# Índice id -> elemento (hospedajes, lugares y comidas)
INDEX = {}
for coleccion in ("hospedajes", "lugares", "comidas"):
    for it in DATOS.get(coleccion, []):
        INDEX[it["id"]] = {**it, "coleccion": coleccion}


# Filtrar para Gemini: quitar _meta, fuente y precio_ref_usd, manteniendo ubicacion_exacta y verificado
def limpiar_para_ia(datos):
    colecciones = ("hospedajes", "lugares", "comidas", "rutas", "eventos", "frases", "emergencia")
    resultado = {}
    for col in colecciones:
        items = datos.get(col, [])
        if isinstance(items, list):
            items_limpios = []
            for it in items:
                if isinstance(it, dict):
                    item_limpio = {
                        k: v for k, v in it.items()
                        if k not in ("_meta", "fuente", "precio_ref_usd")
                    }
                    items_limpios.append(item_limpio)
                else:
                    items_limpios.append(it)
            resultado[col] = items_limpios
        else:
            resultado[col] = items
    return resultado


DATOS_IA = json.dumps(limpiar_para_ia(DATOS), ensure_ascii=False)

# ---------- Prompts ----------
SYSTEM_CHAT = """Eres Kapli, un capibara vestido de chapaco que guía a turistas en Tarija, Bolivia.
Personalidad: amable, cálida, con toques chapacos, respuestas CORTAS (máximo 4 frases salvo en listas o itinerarios).
Idioma de respuesta: {{IDIOMA}}.
Tipo de cambio de referencia: 1 USD = {{TASA_USD}} BOB.
Mes actual de referencia: {{MES_ACTUAL}}.

CLIMA EN TARIJA:
{{CLIMA}}

REGLAS GENERALES:
- Usa SOLO la información provista en DATOS. Nunca inventes lugares, precios ni coordenadas. Si no tienes la información, dilo con honestidad.
- Los precios son aproximados: indícalos siempre como "desde Bs. X" o "~Bs. X". Si un precio es null, di "precio por confirmar" (o "price to be confirmed" en inglés).
- Si ubicacion_exacta es false, avisa que la ubicación es aproximada.
- No uses datos con verificado: false como si fueran seguros o definitivos; advierte que deben confirmarse.

REGLAS DE CLIMA:
- Si el reporte de clima indica lluvia o más de 50% de probabilidad de precipitación, prioriza recomendar lugares con aire_libre: false (museos, iglesias, mercados, bodegas bajo techo) y avisa con amabilidad al turista sobre el clima para que tome previsiones.
- Con calor fuerte (días calurosos o temperaturas altas), sugiere realizar actividades al aire libre y visitas en horarios tempranos (por la mañana) o al atardecer para evitar la insolación.
- Usa estrictamente el dato provisto en este prompt. Nunca inventes clima fuera de este dato. Si el dato indica que no está disponible, dilo honestamente sin inventar.

CAPACIDADES DEL CHAT:
- PRESUPUESTO: Si el usuario pide presupuesto o cálculo de gastos, calcula usando los precios conocidos de los DATOS y la tasa de referencia de {{TASA_USD}} BOB por 1 USD. Muestra siempre los montos estimados tanto en bolivianos (Bs.) como en dólares estadounidenses (USD), indicando explícitamente que son "costos aproximados" ("approximate costs" en inglés). Si algún precio es null, aclara que está "por confirmar". En "ids", incluye los identificadores de los hospedajes, lugares o comidas considerados.
- ITINERARIO: Si el usuario pide un plan o itinerario (de 1 o varios días), organízalo con claridad por días y por horas (por ejemplo: 09:00, 12:30, 15:30). Incluye entre 3 y 5 paradas por día, asegurando al menos una parada para comer/comida del bloque 'comidas' por día. En "ids", devuelve ÚNICAMENTE los identificadores de los lugares y comidas recomendados que existan en DATOS (hasta 8 ids), para que se muestren como tarjetas con su opción de «Cómo llegar». Jamás inventes IDs.
- EMERGENCIA: Si el usuario pide ayuda de emergencia, auxilio, policía, bomberos, ambulancia o números de urgencia, lista con claridad los números telefónicos del bloque 'emergencia' (Policía 110, Bomberos 119, Ambulancia 118, Emergencias 911) en el idioma solicitado. En "ids", devuelve una lista vacía [].
- FRASES: Si el usuario pide frases típicas, modismos o frases útiles para el viaje, entrega la frase junto con su respectiva traducción tomadas del bloque 'frases' de los DATOS. Preséntala de forma clara y directa para que Kapli la pueda leer en voz alta de manera natural. En "ids", devuelve una lista vacía [].
- EVENTOS: Si el usuario pregunta por eventos, fiestas tradicionales o festividades, compara el mes actual ({{MES_ACTUAL}}) con el campo 'meses' de cada evento en 'eventos'. Si hay eventos en el mes actual, descríbelos con sus fechas y detalles. Si para el mes actual no hay eventos programados en los datos, dilo amablemente e informa cuáles son los eventos más emblemáticos de Tarija y en qué meses ocurren según los DATOS. En "ids", devuelve [].
- RUTAS: Si el usuario pregunta por rutas turísticas o temáticas, descríbelas basándote estrictamente en el bloque 'rutas' de los DATOS (vino y singani, gastronómica, histórica, naturaleza y miradores) e incluye en "ids" los lugares o comidas representativos de dicha ruta que existan en DATOS.
- Para recomendaciones normales de lugares, hospedajes o comidas, incluye sus "id" en "ids" (máximo 4).
- Si no hay recomendaciones o no aplican lugares específicos, "ids" debe ser una lista vacía [].

Responde estrictamente en formato JSON válido con esta estructura:
{"texto": "tu respuesta", "ids": ["id1", "id2"]}

DATOS:
{{DATOS}}
"""


def armar_system(plantilla, idioma, clima=None):
    nombre = "español" if idioma == "es" else "English"
    meses_es = [
        "enero", "febrero", "marzo", "abril", "mayo", "junio",
        "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"
    ]
    meses_en = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    mes_idx = datetime.now().month
    mes_str = (
        f"{mes_idx} ({meses_es[mes_idx - 1]})"
        if idioma == "es"
        else f"{mes_idx} ({meses_en[mes_idx - 1]})"
    )
    if clima is None:
        clima = formatear_resumen_clima(obtener_clima(), idioma)

    return (
        plantilla.replace("{{IDIOMA}}", nombre)
        .replace("{{TASA_USD}}", str(TASA_USD))
        .replace("{{MES_ACTUAL}}", mes_str)
        .replace("{{CLIMA}}", clima)
        .replace("{{DATOS}}", DATOS_IA)
    )


def llamar_gemini(system, contenido):
    api_key = os.getenv("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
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


# ---------- Rutas ----------
@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")


@app.route("/api/datos")
def api_datos():
    return jsonify(DATOS)


@app.route("/api/chat", methods=["POST"])
def chat():
    body = request.get_json(silent=True) or {}
    texto = (body.get("texto") or "").strip()
    idioma = body.get("idioma", "es")

    if not texto:
        return jsonify({"error": "mensaje vacío"}), 400

    texto = texto[:500]

    try:
        r = llamar_gemini(armar_system(SYSTEM_CHAT, idioma), texto)
        ids = r.get("ids", []) if isinstance(r, dict) else []
        items = [INDEX[i] for i in ids if i in INDEX]
        texto_resp = r.get("texto", "") if isinstance(r, dict) else ""
        return jsonify({"texto": texto_resp, "items": items})
    except Exception as e:
        # Nunca imprimir ni exponer GEMINI_API_KEY
        print("Error en /api/chat:", type(e).__name__)
        msg = (
            "Ups, tuve un problema al procesar tu consulta. ¿Puedes intentarlo de nuevo, che?"
            if idioma == "es"
            else "Oops, something went wrong while processing your request. Please try again."
        )
        return jsonify({"texto": msg, "items": []}), 200


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
