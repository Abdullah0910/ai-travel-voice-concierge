DESTINATIONS = {
    "kyoto": {
        "name": "Kyoto",
        "country": "Japan",
        "best_for": [
            "traditional culture",
            "temples",
            "Japanese food",
            "history"
        ],
        "description": (
            "Kyoto is a historic Japanese city known for temples, "
            "traditional neighborhoods, gardens, tea culture, and food."
        ),
    },
    "tokyo": {
        "name": "Tokyo",
        "country": "Japan",
        "best_for": [
            "modern culture",
            "food",
            "shopping",
            "technology"
        ],
        "description": (
            "Tokyo combines modern technology and entertainment "
            "with historic neighborhoods, temples, and diverse cuisine."
        ),
    },
    "osaka": {
        "name": "Osaka",
        "country": "Japan",
        "best_for": [
            "food",
            "nightlife",
            "shopping"
        ],
        "description": (
            "Osaka is known for its food culture, lively neighborhoods, "
            "shopping, and relaxed atmosphere."
        ),
    },
}


def search_destination(destination: str):
    key = destination.lower().strip()

    if key in DESTINATIONS:
        return DESTINATIONS[key]

    return {
        "found": False,
        "message": f"No destination data found for '{destination}'."
    }