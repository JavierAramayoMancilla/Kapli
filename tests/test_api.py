import pytest
import app as app_module


def test_index_sirve_html(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"Kapli" in res.data
    assert b"<!DOCTYPE html>" in res.data
    assert b"Open-Meteo.com" in res.data


def test_api_datos_devuelve_tarija_json(client):
    res = client.get("/api/datos")
    assert res.status_code == 200
    data = res.get_json()
    assert isinstance(data, dict)
    assert "centro" in data
    assert "hospedajes" in data
    assert "lugares" in data
    assert "comidas" in data
    # Verifica que existan los 3 datos de ejemplo
    assert any(h["id"] == "hos_01" for h in data["hospedajes"])
    assert any(l["id"] == "lug_01" for l in data["lugares"])
    assert any(c["id"] == "com_01" for c in data["comidas"])


def test_chat_texto_vacio_devuelve_400(client):
    # Texto vacío
    res1 = client.post("/api/chat", json={"texto": ""})
    assert res1.status_code == 400

    # Solo espacios en blanco
    res2 = client.post("/api/chat", json={"texto": "   "})
    assert res2.status_code == 400

    # Sin campo texto
    res3 = client.post("/api/chat", json={})
    assert res3.status_code == 400


def test_chat_ids_inexistentes_se_descartan(client, monkeypatch):
    # Gemini devuelve IDs válidos e inexistentes
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda sys, cont: {
            "texto": "Aquí tienes opciones",
            "ids": ["lug_01", "lug_fantasma", "com_inexistente"],
        },
    )
    res = client.post("/api/chat", json={"texto": "¿Qué lugares hay?"})
    assert res.status_code == 200
    data = res.get_json()
    assert "texto" in data
    assert "items" in data
    # Solo lug_01 existe en tarija.json
    assert len(data["items"]) == 1
    assert data["items"][0]["id"] == "lug_01"
    assert data["items"][0]["nombre"] == app_module.INDEX["lug_01"]["nombre"]


def test_chat_error_gemini_devuelve_200_con_mensaje_es_y_en(client, monkeypatch):
    def _gemini_error(sys, cont):
        raise RuntimeError("Gemini error simulado")

    monkeypatch.setattr(app_module, "llamar_gemini", _gemini_error)

    # En español
    res_es = client.post("/api/chat", json={"texto": "Hola", "idioma": "es"})
    assert res_es.status_code == 200
    data_es = res_es.get_json()
    assert data_es["items"] == []
    assert "problema" in data_es["texto"].lower() or "ups" in data_es["texto"].lower()

    # En inglés
    res_en = client.post("/api/chat", json={"texto": "Hello", "idioma": "en"})
    assert res_en.status_code == 200
    data_en = res_en.get_json()
    assert data_en["items"] == []
    assert "oops" in data_en["texto"].lower() or "wrong" in data_en["texto"].lower()


def test_chat_respuesta_exitosa(client):
    res = client.post("/api/chat", json={"texto": "Recomiéndame algo", "idioma": "es"})
    assert res.status_code == 200
    data = res.get_json()
    assert data["texto"] == "¡Hola, che! Te recomiendo estos lugares."
    assert len(data["items"]) == 1
    assert data["items"][0]["id"] == "lug_01"


def test_chat_capacidad_presupuesto(client, monkeypatch):
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda sys, cont: {
            "texto": (
                "Para 2 días en Tarija calculo ~Bs. 450 (~$64.66 USD) por persona. "
                "Son costos aproximados considerando hospedaje y comidas tradicionales."
            ),
            "ids": ["hos_01", "com_01"],
        },
    )
    # En español
    res_es = client.post(
        "/api/chat",
        json={"texto": "¿Cuánto presupuesto necesito para 2 días?", "idioma": "es"},
    )
    assert res_es.status_code == 200
    data_es = res_es.get_json()
    assert "Bs." in data_es["texto"]
    assert "USD" in data_es["texto"]
    assert "costos aproximados" in data_es["texto"].lower()
    assert len(data_es["items"]) == 2
    assert data_es["items"][0]["id"] == "hos_01"
    assert "precio_desde_bs" in data_es["items"][0]

    # En inglés
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda sys, cont: {
            "texto": (
                "For 2 days in Tarija, expected budget is ~Bs. 450 (~$64.66 USD). "
                "These are approximate costs based on registered rates."
            ),
            "ids": ["hos_01"],
        },
    )
    res_en = client.post(
        "/api/chat",
        json={"texto": "What is the budget for 2 days?", "idioma": "en"},
    )
    assert res_en.status_code == 200
    data_en = res_en.get_json()
    assert data_en["items"][0]["id"] == "hos_01"


def test_chat_capacidad_itinerario(client, monkeypatch):
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda sys, cont: {
            "texto": (
                "¡Claro que sí, che! Aquí tienes un itinerario de 1 día bien chapaco:\n"
                "• 09:00 - Plaza Luis de Fuentes y Vargas para empezar la mañana.\n"
                "• 11:00 - Visita guiada por la histórica Casa Dorada.\n"
                "• 13:00 - Almuerzo tradicional en el Mercado Central para degustar un rico saice.\n"
                "• 16:00 - Paseo por el Mirador Loma de San Juan."
            ),
            "ids": ["lug_01", "lug_02", "com_01", "lug_03"],
        },
    )
    # En español
    res = client.post(
        "/api/chat",
        json={"texto": "Dame un itinerario de 1 día", "idioma": "es"},
    )
    assert res.status_code == 200
    data = res.get_json()
    assert "09:00" in data["texto"]
    assert "13:00" in data["texto"]
    assert len(data["items"]) == 4
    # Al menos una comida
    assert any(it["coleccion"] == "comidas" for it in data["items"])
    # Tarjetas con coordenadas para «Cómo llegar»
    for it in data["items"]:
        assert "lat" in it and "lng" in it
        assert "nombre" in it

    # En inglés
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda sys, cont: {
            "texto": (
                "Here is your 1-day plan:\n"
                "• 09:00 - Main Plaza Luis de Fuentes\n"
                "• 13:00 - Lunch at Central Market\n"
                "• 16:00 - San Juan Viewpoint"
            ),
            "ids": ["lug_01", "com_01", "lug_03"],
        },
    )
    res_en = client.post(
        "/api/chat",
        json={"texto": "Plan a 1-day itinerary for me", "idioma": "en"},
    )
    assert res_en.status_code == 200
    data_en = res_en.get_json()
    assert any(it["coleccion"] == "comidas" for it in data_en["items"])


def test_chat_capacidad_emergencia(client, monkeypatch):
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda sys, cont: {
            "texto": (
                "¡Tranquilo, che! Aquí tienes los números de emergencia en Tarija:\n"
                "• Policía: 110\n"
                "• Bomberos: 119\n"
                "• Ambulancia: 118\n"
                "• Emergencias: 911"
            ),
            "ids": [],
        },
    )
    # En español
    res = client.post(
        "/api/chat",
        json={"texto": "¿Cuáles son los números de emergencia?", "idioma": "es"},
    )
    assert res.status_code == 200
    data = res.get_json()
    assert data["items"] == []
    for num in ("110", "119", "118", "911"):
        assert num in data["texto"]

    # En inglés
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda sys, cont: {
            "texto": (
                "Emergency numbers in Tarija:\n"
                "• Police: 110\n"
                "• Fire department: 119\n"
                "• Ambulance: 118\n"
                "• Emergencies: 911"
            ),
            "ids": [],
        },
    )
    res_en = client.post(
        "/api/chat",
        json={"texto": "What are the emergency numbers?", "idioma": "en"},
    )
    assert res_en.status_code == 200
    data_en = res_en.get_json()
    assert data_en["items"] == []
    assert "110" in data_en["texto"]
    assert "119" in data_en["texto"]
    assert "118" in data_en["texto"]


def test_chat_capacidad_frases(client, monkeypatch):
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda sys, cont: {
            "texto": (
                "¡Una frase bien chapaca, che! «¡Qué chura está Tarija!» significa "
                "«How lovely Tarija is!». Úsala cuando admires nuestros paisajes."
            ),
            "ids": [],
        },
    )
    # En español
    res = client.post(
        "/api/chat",
        json={"texto": "¿Qué frases útiles me recomiendas?", "idioma": "es"},
    )
    assert res.status_code == 200
    data = res.get_json()
    assert data["items"] == []
    assert "Qué chura está Tarija" in data["texto"]
    assert "How lovely Tarija is!" in data["texto"]

    # En inglés
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda sys, cont: {
            "texto": (
                "A very useful local phrase is «¿Cuánto cuesta?», which translates to "
                "«How much is it?». Perfect for markets!"
            ),
            "ids": [],
        },
    )
    res_en = client.post(
        "/api/chat",
        json={"texto": "Give me a useful phrase", "idioma": "en"},
    )
    assert res_en.status_code == 200
    data_en = res_en.get_json()
    assert data_en["items"] == []
    assert "¿Cuánto cuesta?" in data_en["texto"]
    assert "How much is it?" in data_en["texto"]


def test_chat_capacidad_eventos(client, monkeypatch):
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda sys, cont: {
            "texto": (
                "Para este mes no tenemos festivales mayores registrados en Tarija, che. "
                "Pero las grandes fiestas del año son el Carnaval Chapaco (febrero/marzo) "
                "y la Fiesta Grande de San Roque en septiembre."
            ),
            "ids": [],
        },
    )
    # En español
    res = client.post(
        "/api/chat",
        json={"texto": "¿Qué eventos hay este mes?", "idioma": "es"},
    )
    assert res.status_code == 200
    data = res.get_json()
    assert data["items"] == []
    assert "Carnaval Chapaco" in data["texto"] or "San Roque" in data["texto"]

    # En inglés con mes que sí tiene eventos (ej. febrero)
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda sys, cont: {
            "texto": (
                "This month features the famous Carnaval Chapaco with parades and typical music!"
            ),
            "ids": [],
        },
    )
    res_en = client.post(
        "/api/chat",
        json={"texto": "What events are happening this month?", "idioma": "en"},
    )
    assert res_en.status_code == 200
    data_en = res_en.get_json()
    assert data_en["items"] == []
    assert "Carnaval Chapaco" in data_en["texto"]


def test_chat_capacidad_rutas(client, monkeypatch):
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda sys, cont: {
            "texto": (
                "¡Tarija tiene 4 hermosas rutas temáticas, che!\n"
                "🍇 Ruta del vino y singani (bodegas coloniales e industriales)\n"
                "🍲 Ruta gastronómica (mercados, saice, empanadas blanqueadas)\n"
                "🏛️ Ruta histórica (Casa Dorada, Castillo Azul)\n"
                "🌄 Naturaleza y miradores (Loma de San Juan y Rincón de la Vitoria)"
            ),
            "ids": ["lug_01", "lug_02", "com_01"],
        },
    )
    # En español
    res = client.post(
        "/api/chat",
        json={"texto": "¿Qué rutas turísticas hay en Tarija?", "idioma": "es"},
    )
    assert res.status_code == 200
    data = res.get_json()
    assert "Ruta del vino y singani" in data["texto"]
    assert "Ruta gastronómica" in data["texto"]
    assert len(data["items"]) == 3
    assert any(it["id"] == "lug_01" for it in data["items"])

    # En inglés
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda sys, cont: {
            "texto": (
                "Tarija offers 4 themed routes:\n"
                "🍇 Wine and singani route\n"
                "🍲 Food route\n"
                "🏛️ Historic route\n"
                "🌄 Nature and viewpoints"
            ),
            "ids": ["lug_02"],
        },
    )
    res_en = client.post(
        "/api/chat",
        json={"texto": "Tell me about the themed routes in Tarija", "idioma": "en"},
    )
    assert res_en.status_code == 200
    data_en = res_en.get_json()
    assert "Wine and singani route" in data_en["texto"]
    assert len(data_en["items"]) == 1


# ---------- Pruebas de Clima (Open-Meteo) ----------
def test_tabla_weather_codes():
    # Códigos clave
    assert app_module.traducir_weather_code(0, "es") == "despejado"
    assert app_module.traducir_weather_code(0, "en") == "clear"
    assert app_module.traducir_weather_code(3, "es") == "nublado"
    assert app_module.traducir_weather_code(3, "en") == "overcast"
    assert app_module.traducir_weather_code(61, "es") == "lluvia"
    assert app_module.traducir_weather_code(61, "en") == "rain"
    assert app_module.traducir_weather_code(95, "es") == "tormenta"
    assert app_module.traducir_weather_code(95, "en") == "thunderstorm"

    # Fallback
    assert app_module.traducir_weather_code(999, "es") in ("tormenta", "desconocido")


def test_obtener_clima_exitoso_y_cache_30_minutos(monkeypatch):
    # Reset de caché
    app_module.CACHE_CLIMA["timestamp"] = 0.0
    app_module.CACHE_CLIMA["datos"] = None

    datos_falsos = {
        "current": {"temperature_2m": 22.4, "weather_code": 0},
        "daily": {
            "temperature_2m_max": [26.0, 27.5, 25.0],
            "temperature_2m_min": [13.0, 14.0, 12.5],
            "precipitation_probability_max": [10, 20, 15],
            "weather_code": [0, 2, 1],
        },
    }

    llamadas = []

    class MockResponse:
        status_code = 200

        def json(self):
            return datos_falsos

    def mock_get(url, params=None, timeout=None):
        llamadas.append((url, params, timeout))
        assert url == app_module.OPEN_METEO_URL
        assert params["latitude"] == -21.534
        assert params["longitude"] == -64.734
        assert params["timezone"] == "America/La_Paz"
        assert params["forecast_days"] == 3
        assert timeout == 3
        return MockResponse()

    monkeypatch.setattr(app_module.requests, "get", mock_get)

    # 1. Primera llamada: consulta HTTP
    resultado = app_module.obtener_clima()
    assert resultado == datos_falsos
    assert len(llamadas) == 1

    # 2. Segunda llamada dentro de 30 minutos: usa la caché en memoria, no repite HTTP
    resultado2 = app_module.obtener_clima()
    assert resultado2 == datos_falsos
    assert len(llamadas) == 1


def test_obtener_clima_fallo_usa_ultimo_dato_o_none(monkeypatch):
    # Caso A: sin datos en caché y falla la petición
    app_module.CACHE_CLIMA["timestamp"] = 0.0
    app_module.CACHE_CLIMA["datos"] = None

    def mock_fallo(url, params=None, timeout=None):
        raise app_module.requests.RequestException("Timeout de 3s en Open-Meteo")

    monkeypatch.setattr(app_module.requests, "get", mock_fallo)

    resultado_none = app_module.obtener_clima()
    assert resultado_none is None

    # Caso B: falla pero existe un dato previo guardado en caché
    dato_previo = {"current": {"temperature_2m": 20.0, "weather_code": 2}}
    app_module.CACHE_CLIMA["datos"] = dato_previo
    app_module.CACHE_CLIMA["timestamp"] = 0.0  # Forzar expiración

    resultado_previo = app_module.obtener_clima()
    assert resultado_previo == dato_previo


def test_formatear_resumen_clima_tres_lineas():
    datos_clima = {
        "current": {"temperature_2m": 21.5, "weather_code": 0},
        "daily": {
            "temperature_2m_max": [25.0, 26.0, 24.0],
            "temperature_2m_min": [12.0, 13.0, 11.0],
            "precipitation_probability_max": [5, 10, 15],
            "weather_code": [0, 1, 2],
        },
    }

    # Español
    res_es = app_module.formatear_resumen_clima(datos_clima, "es")
    lineas_es = [l for l in res_es.strip().split("\n") if l.strip()]
    assert len(lineas_es) == 3
    assert "21.5°C" in lineas_es[0]
    assert "despejado" in lineas_es[0]
    assert "mín 12.0°C" in lineas_es[1]
    assert "máx 25.0°C" in lineas_es[1]

    # Inglés
    res_en = app_module.formatear_resumen_clima(datos_clima, "en")
    lineas_en = [l for l in res_en.strip().split("\n") if l.strip()]
    assert len(lineas_en) == 3
    assert "21.5°C" in lineas_en[0]
    assert "clear" in lineas_en[0]

    # Caso sin datos (None): también produce exactamente 3 líneas
    res_vacio = app_module.formatear_resumen_clima(None, "es")
    lineas_vacio = [l for l in res_vacio.strip().split("\n") if l.strip()]
    assert len(lineas_vacio) == 3


def test_prompt_inyecta_clima_y_reglas():
    resumen_falso = (
        "Clima actual: 18.0°C, lluvia en Tarija.\n"
        "Hoy: mín 11.0°C, máx 20.0°C, prob. precipitación 80%, condición: lluvia.\n"
        "Pronóstico a 3 días: máx hasta 22.0°C, probabilidad máxima de lluvia 80%."
    )
    system = app_module.armar_system(app_module.SYSTEM_CHAT, "es", clima=resumen_falso)

    assert "CLIMA EN TARIJA:" in system
    assert resumen_falso in system
    # Reglas requeridas
    assert "aire_libre: false" in system
    assert "50% de probabilidad" in system
    assert "calor fuerte" in system
    assert "horarios tempranos" in system
    assert "Nunca inventes clima" in system


def test_chat_con_open_meteo_fallando_no_rompe_chat(client, monkeypatch):
    # Si Open-Meteo falla completamente
    app_module.CACHE_CLIMA["timestamp"] = 0.0
    app_module.CACHE_CLIMA["datos"] = None

    def mock_fallo(url, params=None, timeout=None):
        raise RuntimeError("Open-Meteo no disponible")

    monkeypatch.setattr(app_module.requests, "get", mock_fallo)

    captura_system = []

    def mock_gemini(sys, cont):
        captura_system.append(sys)
        return {
            "texto": "¡Hola, che! Aunque no tengo el clima al día, te recomiendo este lugar.",
            "ids": ["lug_01"],
        }

    monkeypatch.setattr(app_module, "llamar_gemini", mock_gemini)

    # El endpoint /api/chat debe responder 200 sin error
    res = client.post("/api/chat", json={"texto": "¿Qué me recomiendas hoy?", "idioma": "es"})
    assert res.status_code == 200
    data = res.get_json()
    assert "items" in data
    assert len(data["items"]) == 1
    assert data["items"][0]["id"] == "lug_01"

    # Verificar que el prompt incluyó el fallback del clima
    assert len(captura_system) == 1
    assert "CLIMA EN TARIJA:" in captura_system[0]
    assert "no disponibles" in captura_system[0]






