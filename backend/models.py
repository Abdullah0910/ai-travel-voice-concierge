from pydantic import BaseModel, Field
from typing import List


class ItineraryDay(BaseModel):
    day: int = Field(
        description="Day number of the itinerary"
    )

    title: str = Field(
        description="Short title for the day"
    )

    activities: List[str] = Field(
        description="List of recommended activities for this day"
    )

    estimated_cost: float = Field(
        description="Estimated spending for this day in Indian Rupees"
    )


class Itinerary(BaseModel):
    destination: str = Field(
        description="Travel destination"
    )

    summary: str = Field(
        description="Short summary of the recommended trip"
    )

    days: List[ItineraryDay] = Field(
        description="Day-by-day itinerary"
    )

    estimated_total_cost: float = Field(
        description="Estimated total trip cost in Indian Rupees"
    )

    tips: List[str] = Field(
        description="Useful travel tips"
    )


class ItineraryRequest(BaseModel):
    destination: str = Field(
        min_length=2,
        description="Destination the user wants to visit"
    )

    days: int = Field(
        ge=1,
        le=30,
        description="Number of travel days"
    )

    budget: float = Field(
        gt=0,
        description="Maximum travel budget in Indian Rupees"
    )

    interests: List[str] = Field(
        min_length=1,
        description="User's travel interests"
    )

    travel_style: str = Field(
        default="comfortable",
        description="Preferred travel style"
    )


class SaveTripRequest(BaseModel):
    customer_name: str = Field(
        min_length=1,
        description="Name of the traveler"
    )

    itinerary: Itinerary = Field(
        description="Generated travel itinerary"
    )