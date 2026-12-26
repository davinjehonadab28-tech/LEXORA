from config import API_KEY, MODEL_NAME
from google import genai

print("API key loaded:", bool(API_KEY))
print("Key length:", len(API_KEY))
print("Model:", MODEL_NAME)

try:
    client = genai.Client(api_key=API_KEY)

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents="Say Hello from LEXORA AI!"
    )

    print("\nSUCCESS!")
    print(response.text)

except Exception as e:
    print("\nFAILED!")
    print(e)