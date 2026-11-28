import os
import sys
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

# Variables de entorno falsas antes de importar app
os.environ["GEMINI_API_KEY"] = "fake-key-for-tests"
os.environ["GEMINI_MODEL"] = "gemini-2.5-flash"

import app as app_module
from app import app as flask_app


@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as client:
        yield client


@pytest.fixture(autouse=True)
def default_mock_gemini(monkeypatch):
    """Por defecto mockea llamar_gemini para no llamar a la API real."""
    monkeypatch.setattr(
        app_module,
        "llamar_gemini",
        lambda system, contenido: {
            "texto": "¡Hola, che! Te recomiendo estos lugares.",
            "ids": ["lug_01"],
        },
    )
