# routes/delivery.py
from fastapi import APIRouter, Query, HTTPException
import httpx
from data.stores import find_nearest_store, get_delivery_label, haversine_km, FARMNEST_STORES

router = APIRouter(prefix="/delivery", tags=["delivery"])


# ── GET /delivery/nearest-store ───────────────────────────────────────────────
@router.get("/nearest-store")
async def nearest_store(
    lat: float = Query(...),
    lng: float = Query(...)
):
    """Returns the nearest Farmnest store + delivery label."""
    store = find_nearest_store(lat, lng)
    return store


# ── GET /delivery/estimate ────────────────────────────────────────────────────
@router.get("/estimate")
async def delivery_estimate(
    city: str = Query(..., description="User's city from checkout form"),
    state: str = Query("", description="User's state"),
):
    """
    Full delivery estimate:
    1. Geocodes city via Nominatim
    2. Finds nearest Farmnest store
    3. Gets OSRM road distance
    4. Returns ETA label

    Mirrors DeliveryEstimate component in checkout.jsx.
    """
    # 1. Geocode city
    query = f"{city}, {state}, India" if state else f"{city}, India"
    async with httpx.AsyncClient() as client:
        try:
            geo_resp = await client.get(
                "https://nominatim.openstreetmap.org/search",
                params={"q": query, "format": "json", "limit": 1, "accept-language": "en"},
                headers={"Accept": "application/json"},
                timeout=10,
            )
            geo_data = geo_resp.json()
        except Exception:
            raise HTTPException(status_code=502, detail="Geocoding service unavailable")

    if not geo_data:
        raise HTTPException(status_code=404, detail=f"Could not geocode city: {city}")

    user_lat = float(geo_data[0]["lat"])
    user_lng = float(geo_data[0]["lon"])

    # 2. Find nearest store
    store = find_nearest_store(user_lat, user_lng)
    straight_km = haversine_km(store["lat"], store["lng"], user_lat, user_lng)
    same_city = store["city"].lower() == city.lower()

    # 3. Same-city → synthetic road estimate
    if same_city or straight_km < 3:
        road_km = round(max(1.5, straight_km * 1.4) * 10) / 10
        label = get_delivery_label(road_km)
        return {
            "storeName": f"Farmnest {store['city']} Store",
            "storeCity": store["city"],
            "storeState": store["state"],
            "userCity": city,
            "distKm": road_km,
            "etaMins": round(road_km * 3),
            "label": label,
            "intraCity": True,
        }

    # 4. Different city → OSRM real road distance
    async with httpx.AsyncClient() as client:
        try:
            osrm_url = (
                f"https://router.project-osrm.org/route/v1/driving/"
                f"{store['lng']},{store['lat']};{user_lng},{user_lat}"
                f"?overview=false"
            )
            osrm_resp = await client.get(osrm_url, timeout=10)
            osrm_data = osrm_resp.json()
        except Exception:
            # Fallback to haversine × 1.4
            road_km = round(straight_km * 1.4 * 10) / 10
            label = get_delivery_label(road_km)
            return {
                "storeName": f"Farmnest {store['city']} Store",
                "storeCity": store["city"],
                "storeState": store["state"],
                "userCity": city,
                "distKm": road_km,
                "etaMins": round(road_km * 2),
                "label": label,
                "intraCity": False,
                "fallback": True,
            }

    if osrm_data.get("code") != "Ok":
        raise HTTPException(status_code=502, detail="Route calculation failed")

    road_km = round(osrm_data["routes"][0]["distance"] / 1000 * 10) / 10
    eta_mins = round(osrm_data["routes"][0]["duration"] / 60)
    label = get_delivery_label(road_km)

    return {
        "storeName": f"Farmnest {store['city']} Store",
        "storeCity": store["city"],
        "storeState": store["state"],
        "userCity": city,
        "distKm": max(1.0, road_km),
        "etaMins": max(1, eta_mins),
        "label": label,
        "intraCity": False,
    }


# ── GET /delivery/stores ──────────────────────────────────────────────────────
@router.get("/stores")
async def get_all_stores():
    """Returns all 45 Farmnest store locations."""
    return FARMNEST_STORES
