# Backend Flask: /, /api/datos, /api/chat, /api/itinerario (ver README «Backend (Flask)»)
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
r = client.models.generate_content(
    model=os.getenv("GEMINI_MODEL"),
    contents="Di hola en una frase como un capibara chapaco.",
)
print(r.text)