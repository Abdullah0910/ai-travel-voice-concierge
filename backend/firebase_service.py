import firebase_admin
from firebase_admin import credentials, firestore
from pathlib import Path


# Location of the Firebase service account file
BASE_DIR = Path(__file__).resolve().parent
SERVICE_ACCOUNT_FILE = BASE_DIR / "firebase-service-account.json"


# Initialize Firebase only once
if not firebase_admin._apps:
    cred = credentials.Certificate(str(SERVICE_ACCOUNT_FILE))
    firebase_admin.initialize_app(cred)


db = firestore.client()


def save_trip(trip_data: dict) -> str:
    """
    Save a generated travel itinerary to Firestore.
    """

    trip_ref = db.collection("trips").document()

    trip_ref.set(trip_data)

    return trip_ref.id


def get_trip(trip_id: str):
    """
    Retrieve a saved trip from Firestore.
    """

    trip_ref = db.collection("trips").document(trip_id)

    document = trip_ref.get()

    if not document.exists:
        return None

    return {
        "trip_id": document.id,
        **document.to_dict()
    }