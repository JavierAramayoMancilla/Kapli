import pytest
import app as app_module


def test_index_sirve_html(client):
    res = client.get("/")
    assert res.status_code == 200
    assert b"Kapli" in res.data
    assert b"<!DOCTYPE html>" in res.data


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





