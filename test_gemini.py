
from google import genai
from google.genai import types

from config import get_gemini_api_key, get_gemini_model
from models import MarketingPack

client = genai.Client(api_key=get_gemini_api_key())

print("Testing model:", get_gemini_model())

config = types.GenerateContentConfig(
    response_mime_type="application/json",
    response_schema=MarketingPack,
    temperature=0.7,
)

try:
    response = client.models.generate_content(
        model=get_gemini_model(),
        contents="Generate a short marketing pack for a local bakery.",
        config=config,
    )

    print("\nSTRUCTURED GENERATION SUCCESSFUL")
    print(response.text)

except Exception as error:
    print("\nSTRUCTURED GENERATION FAILED")
    print("Error type:", type(error).__name__)
    print("Error details:", str(error))
