# /api/datos, /api/chat, /api/itinerario con llamar_gemini mockeado
import json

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
    assert "lat" in data["centro"]
    assert "lng" in data["centro"]
