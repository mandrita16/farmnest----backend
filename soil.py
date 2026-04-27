# routes/soil.py
from fastapi import APIRouter, Query, HTTPException
from typing import Optional
import httpx

from data.soil_database import get_soil_data_for_location, SOIL_DATABASE

router = APIRouter(prefix="/soil", tags=["soil"])

OPEN_METEO_URL = "https://api.open-meteo.com/v1/forecast"
NOMINATIM_URL  = "https://nominatim.openstreetmap.org/search"


async def fetch_coordinates(city: str, state: str) -> tuple[float, float] | None:
    """Geocode city+state to lat/lng using Nominatim (free, no API key)."""
    query = f"{city}, {state}, India"
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.get(
                NOMINATIM_URL,
                params={"q": query, "format": "json", "limit": 1, "accept-language": "en"},
                headers={"Accept": "application/json"},
                timeout=8,
            )
            data = resp.json()
            if data:
                return float(data[0]["lat"]), float(data[0]["lon"])
        except Exception:
            pass
    return None


async def fetch_weather(lat: float, lng: float) -> dict | None:
    """
    Fetch real-time weather from Open-Meteo (free, no API key).
    Returns temperature, humidity, soil_moisture, soil_temperature.
    """
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.get(
                OPEN_METEO_URL,
                params={
                    "latitude": lat,
                    "longitude": lng,
                    "current": "temperature_2m,relative_humidity_2m,soil_temperature_0cm,soil_moisture_0_to_1cm",
                    "timezone": "Asia/Kolkata",
                },
                timeout=8,
            )
            data = resp.json()
            current = data.get("current", {})
            return {
                "temperature":       current.get("temperature_2m"),
                "humidity":          current.get("relative_humidity_2m"),
                "soilTemperature":   current.get("soil_temperature_0cm"),
                "soilMoisture":      round(current.get("soil_moisture_0_to_1cm", 0) * 100, 1),
            }
        except Exception:
            return None


# ── GET /soil/data ────────────────────────────────────────────────────────────
@router.get("/data")
async def get_soil_data(
    city:  str = Query(..., description="City name, e.g. Kolkata"),
    state: str = Query(..., description="State name, e.g. West Bengal"),
):
    """
    Returns full soil analysis for a location:
    - Soil type, pH range, moisture range, NPK nutrients
    - Recommended crops with suitability ratings
    - Real-time weather (temperature, humidity, soil temp/moisture)

    Mirrors the data flow in SoilMonitoringSystem.jsx
    """
    # 1. Static soil data from ICAR database
    soil_info = get_soil_data_for_location(city, state)

    # 2. Geocode for weather
    coords = await fetch_coordinates(city, state)
    weather = None
    if coords:
        weather = await fetch_weather(coords[0], coords[1])

    # 3. Calculate derived values
    if soil_info and weather:
        avg_moisture = (soil_info["moisture"]["min"] + soil_info["moisture"]["max"]) / 2
        humidity_factor = ((weather.get("humidity", 50) - 50) / 100) * 10
        moisture = round(max(0, min(100, avg_moisture + humidity_factor)))

        soil_temp = (
            weather.get("soilTemperature")
            or (weather.get("temperature", 28) - 3)
        )
        avg_ph = round((soil_info["ph"]["min"] + soil_info["ph"]["max"]) / 2, 1)

        return {
            "city":     city,
            "state":    state,
            "soilInfo": soil_info,
            "weather":  weather,
            "computed": {
                "moisture":    moisture,
                "temperature": soil_temp,
                "ph":          avg_ph,
                "soilType":    soil_info["soilType"],
                "nutrients":   soil_info["nutrients"],
            },
            "recommendedCrops": soil_info.get("crops", []),
        }

    elif soil_info:
        avg_ph       = round((soil_info["ph"]["min"] + soil_info["ph"]["max"]) / 2, 1)
        avg_moisture = round((soil_info["moisture"]["min"] + soil_info["moisture"]["max"]) / 2)
        return {
            "city":     city,
            "state":    state,
            "soilInfo": soil_info,
            "weather":  None,
            "computed": {
                "moisture":    avg_moisture,
                "temperature": 25,
                "ph":          avg_ph,
                "soilType":    soil_info["soilType"],
                "nutrients":   soil_info["nutrients"],
            },
            "recommendedCrops": soil_info.get("crops", []),
        }

    else:
        # Unknown region — weather-only fallback
        if not weather:
            raise HTTPException(status_code=404, detail=f"No soil data found for {city}, {state}")
        moisture = round((weather.get("humidity", 50) or 50) * 0.7)
        return {
            "city":     city,
            "state":    state,
            "soilInfo": None,
            "weather":  weather,
            "computed": {
                "moisture":    moisture,
                "temperature": (weather.get("temperature", 28) - 3),
                "ph":          6.5,
                "soilType":    "Data not available for this region",
                "nutrients":   {"nitrogen": "N/A", "phosphorus": "N/A", "potassium": "N/A"},
            },
            "recommendedCrops": [
                {"name": "Rice",       "suitability": "Medium", "season": "Kharif",   "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                {"name": "Wheat",      "suitability": "Medium", "season": "Rabi",     "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                {"name": "Vegetables", "suitability": "Medium", "season": "All Year", "image": "https://images.unsplash.com/photo-1540420773420-3366772f4999?w=400"},
            ],
        }


# ── GET /soil/states ──────────────────────────────────────────────────────────
@router.get("/states")
async def get_supported_states():
    """Returns all states that have soil data in the database."""
    return {
        "states": list(SOIL_DATABASE.keys()),
        "total":  len(SOIL_DATABASE),
    }
