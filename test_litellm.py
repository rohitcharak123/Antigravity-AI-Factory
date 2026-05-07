import os
import litellm
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")
os.environ["GEMINI_API_KEY"] = key

models_to_test = ["gemini/gemini-1.5-flash", "gemini/gemini-pro", "gemini/gemini-1.5-pro"]

for model in models_to_test:
    print(f"Testing {model}...")
    try:
        response = litellm.completion(
            model=model,
            messages=[{"role": "user", "content": "hi"}]
        )
        print(f"Success for {model}! Response: {response.choices[0].message.content}")
        break
    except Exception as e:
        print(f"Failed for {model}! Error: {e}")
