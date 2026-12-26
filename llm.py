from google import genai
from google.genai import types

from config import API_KEY, MODEL_NAME
from prompts import PROMPTS


# Initialize Gemini client
client = genai.Client(api_key=API_KEY)


def generate_content(mode, user_input, temperature=0.7):

    # Validate mode
    if mode not in PROMPTS:
        raise ValueError("Invalid writing mode selected.")

    # Validate input
    if not user_input.strip():
        raise ValueError("Please enter some input.")

    # Create prompt
    prompt = f"""
{PROMPTS[mode]}

User Requirements:
{user_input}

Generate the requested content now.
"""

    # Generate response using Gemini
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temperature,
            max_output_tokens=3000
        )
    )

    # Validate response
    if not response.text:
        raise RuntimeError("Gemini returned an empty response.")

    return response.text