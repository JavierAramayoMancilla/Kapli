import os
import sys
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

os.environ["GEMINI_API_KEY"] = "fake-key-for-tests"
os.environ["GEMINI_MODEL"] = "gemini-2.5-flash"

from app import app as flask_app

@pytest.fixture
def client():
    flask_app.config["TESTING"] = True
    with flask_app.test_client() as client:
        yield client
