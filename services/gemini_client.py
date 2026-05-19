import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

_client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def send_prompt(prompt: str, context: list[dict] | None = None) -> str:
    messages = []
    
    if context:
        for turn in context:
            messages.append({"role": turn["role"], "parts": [{"text": turn["parts"]}]})
    
    messages.append({"role": "user", "parts": [{"text": prompt}]})
    
    response = _client.models.generate_content(
        model="gemini-3.1-flash-lite",
        contents=messages,
    )
    
    return response.text