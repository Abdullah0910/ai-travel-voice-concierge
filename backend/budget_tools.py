from typing import Dict


DESTINATION_COSTS: Dict[str, dict] = {
    "kyoto": {
        "daily_hotel": 9000,
        "daily_food": 4000,
        "daily_transport": 1500,
        "daily_activities": 3000,
    },
    "tokyo": {
        "daily_hotel": 10000,
        "daily_food": 4500,
        "daily_transport": 1800,
        "daily_activities": 3500,
    },
    "osaka": {
        "daily_hotel": 8000,
        "daily_food": 4000,
        "daily_transport": 1500,
        "daily_activities": 2500,
    },
}


def estimate_budget(
    destination: str,
    days: int,
) -> dict:

    key = destination.lower().strip()

    if key not in DESTINATION_COSTS:
        return {
            "found": False,
            "message": f"No budget data available for {destination}."
        }

    costs = DESTINATION_COSTS[key]

    hotel = costs["daily_hotel"] * days
    food = costs["daily_food"] * days
    transport = costs["daily_transport"] * days
    activities = costs["daily_activities"] * days

    total = hotel + food + transport + activities

    return {
        "destination": destination,
        "days": days,
        "hotel": hotel,
        "food": food,
        "transport": transport,
        "activities": activities,
        "estimated_total": total,
        "currency": "INR"
    }