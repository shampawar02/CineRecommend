import tomllib
from google import genai
from google.genai import types

with open(".streamlit/secrets.toml", "rb") as f:
    secrets = tomllib.load(f)

client = genai.Client(
    api_key=secrets["GEMINI_API_KEY"],
    http_options=types.HttpOptions(timeout=120000)
)

print("Testing Gemini 3.5 Flash-Lite...", flush=True)

try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents="Recommend five popular science fiction movies."
    )

    print("\nSUCCESS!")
    print(response.text)

except Exception as e:
    print("\nFAILED:", type(e).__name__)
    print("DETAILS:", str(e))