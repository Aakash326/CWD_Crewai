"""
Travel planning tools for the CWD agentic system.
"""
from crewai.tools import tool
from typing import Dict, List
import json


@tool("Search for flights")
def search_flights(origin: str, destination: str, date: str, passengers: int) -> Dict:
    """
    Search for available flights between cities.

    Args:
        origin: Departure city (e.g., "New York")
        destination: Arrival city (e.g., "Paris")
        date: Travel date in YYYY-MM-DD format
        passengers: Number of passengers

    Returns:
        Dictionary containing flight options with prices and details
    """
    # Simulated flight search results
    flights = {
        "search_params": {
            "origin": origin,
            "destination": destination,
            "date": date,
            "passengers": passengers
        },
        "flights": [
            {
                "flight_id": "FL001",
                "airline": "Air France",
                "price": 450,
                "departure_time": "10:00 AM",
                "arrival_time": "11:30 PM",
                "duration": "7h 30m",
                "stops": 0
            },
            {
                "flight_id": "FL002",
                "airline": "Delta Airlines",
                "price": 520,
                "departure_time": "2:00 PM",
                "arrival_time": "3:45 AM+1",
                "duration": "8h 45m",
                "stops": 1
            }
        ]
    }
    return flights


@tool("Search for hotels")
def search_hotels(location: str, check_in: str, check_out: str, guests: int) -> Dict:
    """
    Search for available hotels in a location.

    Args:
        location: City or area (e.g., "Paris")
        check_in: Check-in date in YYYY-MM-DD format
        check_out: Check-out date in YYYY-MM-DD format
        guests: Number of guests

    Returns:
        Dictionary containing hotel options with prices and amenities
    """
    # Simulated hotel search results
    hotels = {
        "search_params": {
            "location": location,
            "check_in": check_in,
            "check_out": check_out,
            "guests": guests
        },
        "hotels": [
            {
                "hotel_id": "HT001",
                "name": "Grand Hotel Paris",
                "price_per_night": 180,
                "rating": 4.5,
                "amenities": ["WiFi", "Breakfast", "Pool", "Gym"]
            },
            {
                "hotel_id": "HT002",
                "name": "Boutique Hotel Le Marais",
                "price_per_night": 150,
                "rating": 4.7,
                "amenities": ["WiFi", "Breakfast", "City View"]
            }
        ]
    }
    return hotels


@tool("Search for activities")
def search_activities(location: str, date: str, interests: List[str]) -> Dict:
    """
    Search for activities and experiences in a location.

    Args:
        location: City or area (e.g., "Paris")
        date: Date for activities in YYYY-MM-DD format
        interests: List of interest categories (e.g., ["museums", "food"])

    Returns:
        Dictionary containing available activities with prices and details
    """
    # Simulated activity search results
    activities = {
        "search_params": {
            "location": location,
            "date": date,
            "interests": interests
        },
        "activities": [
            {
                "activity_id": "ACT001",
                "name": "Louvre Museum Tour",
                "price": 60,
                "duration": "3 hours",
                "rating": 4.8,
                "category": "museums"
            },
            {
                "activity_id": "ACT002",
                "name": "Seine River Cruise & Dinner",
                "price": 95,
                "duration": "2.5 hours",
                "rating": 4.6,
                "category": "food"
            },
            {
                "activity_id": "ACT003",
                "name": "Eiffel Tower Priority Access",
                "price": 45,
                "duration": "2 hours",
                "rating": 4.9,
                "category": "landmarks"
            }
        ]
    }
    return activities
