# routes/products.py
from fastapi import APIRouter, Query, HTTPException
from typing import Optional, List
from core.database import get_products_collection

router = APIRouter(prefix="/products", tags=["products"])


def serialize_product(p: dict) -> dict:
    p["id"] = str(p["_id"])
    del p["_id"]
    return p


# ── GET /products ─────────────────────────────────────────────────────────────
@router.get("/")
async def get_products(
    category: Optional[str] = Query(None, description="Fruits | Vegetables | Grains"),
    min_price: Optional[float] = Query(None),
    max_price: Optional[float] = Query(None),
    min_rating: Optional[float] = Query(None),
    search: Optional[str] = Query(None),
    sort: Optional[str] = Query(None, description="priceAsc | priceDesc | nameAsc | nameDesc"),
):
    """
    Returns products with optional filters.
    Mirrors the frontend filtering logic in home.jsx exactly.
    """
    collection = get_products_collection()
    query = {}

    # Category filter
    if category:
        cats = [c.strip() for c in category.split(",")]
        query["category"] = {"$in": cats}

    # Price range filter
    if min_price is not None or max_price is not None:
        query["price"] = {}
        if min_price is not None:
            query["price"]["$gte"] = min_price
        if max_price is not None:
            query["price"]["$lte"] = max_price

    # Rating filter
    if min_rating is not None:
        query["rating"] = {"$gte": min_rating}

    # Search filter (title + description)
    if search:
        query["$or"] = [
            {"title": {"$regex": search, "$options": "i"}},
            {"description": {"$regex": search, "$options": "i"}},
        ]

    products = await collection.find(query).to_list(length=200)
    products = [serialize_product(p) for p in products]

    # Sort
    sort_map = {
        "priceAsc":  lambda x: x["price"],
        "priceDesc": lambda x: -x["price"],
        "nameAsc":   lambda x: x["title"].lower(),
        "nameDesc":  lambda x: x["title"].lower(),
    }
    reverse_map = {"priceDesc": True, "nameDesc": True}

    if sort and sort in sort_map:
        products.sort(key=sort_map[sort], reverse=reverse_map.get(sort, False))

    return products


# ── GET /products/{product_id} ────────────────────────────────────────────────
@router.get("/{product_id}")
async def get_product(product_id: str):
    from bson import ObjectId
    collection = get_products_collection()
    try:
        product = await collection.find_one({"_id": ObjectId(product_id)})
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid product ID")
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return serialize_product(product)
