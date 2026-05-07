import os
import requests
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")
url = f"https://generativelanguage.googleapis.com/v1beta/models?key={key}"

print(f"Fetching available models...")
try:
    response = requests.get(url)
    if response.status_code == 200:
        models = response.json().get('models', [])
        for m in models:
            print(f"- {m['name']} ({m['supportedGenerationMethods']})")
    else:
        print(f"Failed! Status: {response.status_code}, Body: {response.text}")
except Exception as e:
    print(f"Error: {e}")
