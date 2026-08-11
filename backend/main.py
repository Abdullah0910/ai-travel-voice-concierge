from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
from pydantic import BaseModel

from firebase_service import save_trip, get_trip
from budget_tools import estimate_budget
from travel_tools import search_destination
from models import ItineraryRequest, SaveTripRequest
from gemini_service import generate_itinerary, parse_travel_request
from voice_service import text_to_speech


# ============================================================
# APP
# ============================================================

app = FastAPI(
    title="AI Travel Voice Concierge",
    description="Backend API for an AI-powered voice travel assistant.",
    version="1.0.0",
)


# ============================================================
# CORS
# ============================================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============================================================
# ROOT
# ============================================================

@app.get("/")
def root():
    return {
        "name": "AI Travel Voice Concierge",
        "status": "running"
    }


# ============================================================
# HEALTH
# ============================================================

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


# ============================================================
# DESTINATION SEARCH
# ============================================================

@app.get("/api/destinations/{destination}")
def destination(destination: str):
    try:
        return search_destination(destination)

    except Exception as e:
        print("DESTINATION ERROR:", repr(e))

        raise HTTPException(
            status_code=500,
            detail=f"Destination search failed: {str(e)}"
        )


# ============================================================
# BUDGET
# ============================================================

@app.get("/api/budget/{destination}/{days}")
def budget(destination: str, days: int):
    try:
        return estimate_budget(destination, days)

    except Exception as e:
        print("BUDGET ERROR:", repr(e))

        raise HTTPException(
            status_code=500,
            detail=f"Budget estimation failed: {str(e)}"
        )


# ============================================================
# VOICE REQUEST MODEL
# ============================================================

class VoiceRequest(BaseModel):
    transcript: str


# ============================================================
# TEXT-TO-SPEECH REQUEST MODEL
# ============================================================

class SpeakRequest(BaseModel):
    text: str


# ============================================================
# PARSE VOICE REQUEST
# ============================================================

@app.post("/api/voice/parse")
def parse_voice_request(request: VoiceRequest):

    try:

        print("VOICE TRANSCRIPT:")
        print(request.transcript)

        result = parse_travel_request(
            request.transcript
        )

        print("PARSED TRAVEL REQUEST:")
        print(result)

        return {
            "success": True,
            "data": result
        }

    except Exception as e:

        print(
            "VOICE PARSE ERROR:",
            repr(e)
        )

        raise HTTPException(
            status_code=500,
            detail=f"Could not understand the travel request: {str(e)}"
        )


# ============================================================
# GENERATE AI ITINERARY
# ============================================================

@app.post("/api/itinerary")
def create_itinerary(request: ItineraryRequest):

    try:

        print("GENERATING ITINERARY...")
        print(
            "Destination:",
            request.destination
        )

        itinerary = generate_itinerary(
            request
        )

        print("ITINERARY GENERATED SUCCESSFULLY")

        return itinerary.model_dump()

    except Exception as e:

        print(
            "ITINERARY ERROR:",
            repr(e)
        )

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )


# ============================================================
# SAVE TRIP
# ============================================================

@app.post("/api/trips")
def create_trip(request: SaveTripRequest):

    try:

        trip_data = {
            "customer_name": request.customer_name,
            "itinerary": request.itinerary.model_dump()
        }

        print("SAVING TRIP...")

        trip_id = save_trip(
            trip_data
        )

        print(
            "TRIP SAVED:",
            trip_id
        )

        return {
            "success": True,
            "trip_id": trip_id,
            "message": "Trip saved successfully."
        }

    except Exception as e:

        print(
            "SAVE TRIP ERROR:",
            repr(e)
        )

        raise HTTPException(
            status_code=500,
            detail=f"Could not save trip: {str(e)}"
        )


# ============================================================
# RETRIEVE TRIP
# ============================================================

@app.get("/api/trips/{trip_id}")
def retrieve_trip(trip_id: str):

    try:

        trip = get_trip(
            trip_id
        )

        if not trip:

            return {
                "success": False,
                "message": "Trip not found."
            }

        return {
            "success": True,
            "trip": trip
        }

    except Exception as e:

        print(
            "GET TRIP ERROR:",
            repr(e)
        )

        raise HTTPException(
            status_code=500,
            detail=f"Could not retrieve trip: {str(e)}"
        )


# ============================================================
# ELEVENLABS TEXT-TO-SPEECH
# ============================================================

@app.post("/api/voice/speak")
def speak(request: SpeakRequest):

    try:

        if not request.text.strip():

            raise ValueError(
                "Text cannot be empty."
            )

        print(
            "VOICE REQUEST:",
            request.text
        )

        audio = text_to_speech(
            request.text
        )

        print(
            "Returning audio to frontend:",
            len(audio),
            "bytes"
        )

        return Response(
            content=audio,
            media_type="audio/mpeg",
            headers={
                "Content-Disposition":
                    "inline; filename=voice.mp3"
            }
        )

    except Exception as e:

        print(
            "VOICE ENDPOINT ERROR:",
            repr(e)
        )

        raise HTTPException(
            status_code=500,
            detail=f"Voice generation failed: {str(e)}"
        )