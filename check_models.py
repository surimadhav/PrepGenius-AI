import google.generativeai as genai
import os

api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    print("❌ Error: GEMINI_API_KEY is not set!")
else:
    genai.configure(api_key=api_key)
    print(f"✅ Key found: {api_key[:5]}...")
    print("🔍 Checking available models...")
    try:

        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f" - {m.name}")
    except Exception as e:
        print(f"❌ Error listing models: {e}")

