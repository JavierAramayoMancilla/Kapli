import os
import json
from datetime import datetime
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

app = Flask(__name__, static_folder="static", static_url_path="")
CORS(app)

# Constante de tipo de cambio
TASA_USD = 6.96  # verificar

MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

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

REGLAS GENERALES:
- Usa SOLO la información provista en DATOS. Nunca inventes lugares, precios ni coordenadas. Si no tienes la información, dilo con honestidad.
- Los precios son aproximados: indícalos siempre como "desde Bs. X" o "~Bs. X". Si un precio es null, di "precio por confirmar" (o "price to be confirmed" en inglés).
- Si ubicacion_exacta es false, avisa que la ubicación es aproximada.
- No uses datos con verificado: false como si fueran seguros o definitivos; advierte que deben confirmarse.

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


def armar_system(plantilla, idioma):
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
    return (
        plantilla.replace("{{IDIOMA}}", nombre)
        .replace("{{TASA_USD}}", str(TASA_USD))
        .replace("{{MES_ACTUAL}}", mes_str)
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
