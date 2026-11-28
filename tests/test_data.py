import os
import json
import pytest

RUTA_TARIJA = os.path.join(os.path.dirname(__file__), "..", "tarija.json")


@pytest.fixture(scope="module")
def datos():
    with open(RUTA_TARIJA, "r", encoding="utf-8") as f:
        return json.load(f)


def test_ids_unicos_y_con_prefijo_correcto(datos):
    prefijos = [
        ("hospedajes", "hos_"),
        ("lugares", "lug_"),
        ("comidas", "com_"),
        ("eventos", "evt_"),
    ]
    ids = []
    for col, prefijo in prefijos:
        for item in datos.get(col, []):
            item_id = item.get("id")
            assert item_id is not None, f"Item sin id en colección {col}"
            assert item_id.startswith(prefijo), (
                f"ID '{item_id}' no comienza con prefijo esperado '{prefijo}'"
            )
            ids.append(item_id)

    # Verificar que sean únicos
    assert len(ids) == len(set(ids)), f"Existen IDs duplicados: {[x for x in ids if ids.count(x) > 1]}"


def test_lat_y_lng_en_rango_de_tarija(datos):
    # Rango geográfico del departamento de Tarija: lat entre -23.0 y -21.0, lng entre -65.5 y -64.0
    lat_min, lat_max = -23.0, -21.0
    lng_min, lng_max = -65.5, -64.0

    centro = datos.get("centro", {})
    assert lat_min <= centro.get("lat", 0) <= lat_max, "Latitud de 'centro' fuera de rango"
    assert lng_min <= centro.get("lng", 0) <= lng_max, "Longitud de 'centro' fuera de rango"

    for col in ("hospedajes", "lugares", "comidas"):
        for item in datos.get(col, []):
            lat = item.get("lat")
            lng = item.get("lng")
            assert lat is not None and lng is not None, f"Item {item.get('id')} sin coordenadas"
            assert lat_min <= lat <= lat_max, f"Item {item.get('id')} lat fuera de rango ({lat})"
            assert lng_min <= lng <= lng_max, f"Item {item.get('id')} lng fuera de rango ({lng})"


def test_textos_es_y_en_presentes(datos):
    # Rutas: nombre debe tener es y en
    for ruta in datos.get("rutas", []):
        assert "es" in ruta.get("nombre", {}) and ruta["nombre"]["es"]
        assert "en" in ruta.get("nombre", {}) and ruta["nombre"]["en"]

    # Hospedajes, lugares, comidas, eventos: descripcion con es y en
    for col in ("hospedajes", "lugares", "comidas", "eventos"):
        for item in datos.get(col, []):
            desc = item.get("descripcion", {})
            assert isinstance(desc, dict), f"Item {item.get('id')} descripción no es dict"
            assert "es" in desc and desc["es"], f"Item {item.get('id')} falta descripcion en 'es'"
            assert "en" in desc and desc["en"], f"Item {item.get('id')} falta descripcion en 'en'"

    # Frases: es y en presentes
    for frase in datos.get("frases", []):
        assert "es" in frase and frase["es"]
        assert "en" in frase and frase["en"]

    # Emergencia: nombre con es y en
    for em in datos.get("emergencia", []):
        nombre = em.get("nombre", {})
        assert "es" in nombre and nombre["es"]
        assert "en" in nombre and nombre["en"]


def test_precios_null_o_mayores_o_iguales_a_cero(datos):
    for hosp in datos.get("hospedajes", []):
        p = hosp.get("precio_desde_bs")
        assert p is None or p >= 0, f"Hospedaje {hosp.get('id')} precio inválido: {p}"

    for lug in datos.get("lugares", []):
        p = lug.get("precio_entrada_bs")
        assert p is None or p >= 0, f"Lugar {lug.get('id')} precio inválido: {p}"

    for com in datos.get("comidas", []):
        p = com.get("precio_aprox_bs")
        assert p is None or p >= 0, f"Comida {com.get('id')} precio inválido: {p}"


def test_rutas_de_lugares_y_comidas_existen_en_rutas(datos):
    rutas_declaradas = {r["id"] for r in datos.get("rutas", [])}
    for col in ("lugares", "comidas"):
        for item in datos.get(col, []):
            for r in item.get("rutas", []):
                assert r in rutas_declaradas, (
                    f"Item {item.get('id')} referencia ruta desconocida '{r}'"
                )


def test_eventos_meses_entre_1_y_12(datos):
    eventos = datos.get("eventos", [])
    assert len(eventos) > 0, "No hay eventos declarados"
    for evt in eventos:
        meses = evt.get("meses", [])
        assert isinstance(meses, list) and len(meses) > 0, f"Evento {evt.get('id')} sin meses válidos"
        for m in meses:
            assert isinstance(m, int) and 1 <= m <= 12, f"Evento {evt.get('id')} mes inválido: {m}"
