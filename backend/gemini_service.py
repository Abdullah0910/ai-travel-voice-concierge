import os
import json

from google import genai
from google.genai import types
from dotenv import load_dotenv

from models import Itinerary, ItineraryRequest

load_dotenv()


# ==========================================
# GEMINI CONFIGURATION
# ==========================================

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY is not configured. "
        "Add it to backend/.env"
    )


client = genai.Client(
    api_key=GEMINI_API_KEY
)


# ==========================================
# GENERATE ITINERARY
# ==========================================

def generate_itinerary(
    request: ItineraryRequest
) -> Itinerary:

    interests = ", ".join(
        request.interests
    )

    prompt = f"""
You are an expert travel planning assistant.

Create a personalized travel itinerary using
the following requirements:

Destination:
{request.destination}

Number of days:
{request.days}

Maximum budget:
₹{request.budget:,.0f}

Interests:
{interests}

Travel style:
{request.travel_style}

Requirements:

1. Create exactly {request.days} itinerary days.
2. Prioritize the user's interests.
3. Keep the estimated total cost within the user's budget.
4. Include realistic activities for each day.
5. Avoid scheduling too many activities in one day.
6. Include culturally relevant experiences.
7. Provide estimated daily spending in Indian Rupees.
8. Provide practical travel tips.
9. Do not invent specific booking confirmations.
10. If information is uncertain, provide a reasonable general recommendation rather than pretending it is guaranteed.
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=Itinerary,
        ),
    )

    return Itinerary.model_validate_json(
        response.text
    )


# ==========================================
# PARSE VOICE TRAVEL REQUEST
# ==========================================

def parse_travel_request(
    transcript: str
):

    prompt = f"""
You are a travel assistant that extracts
structured information from natural-language
travel requests.

User request:

{transcript}

Return ONLY valid JSON.

Use exactly this structure:

{{
    "destination": "",
    "days": 0,
    "budget": 0,
    "interests": [],
    "travel_style": "comfortable"
}}

Rules:

- destination should be a city or travel destination.
- days should be an integer.
- budget should be a number in Indian Rupees.
- If the user does not mention a budget, return 0.
- interests should be a list of strings.
- travel_style must be one of:
  budget
  comfortable
  luxury
- Do not add explanations.
- Do not use markdown.
- Return JSON only.
"""

    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_mime_type="application/json"
        ),
    )

    return json.loads(
        response.text
    )