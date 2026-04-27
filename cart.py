# routes/cart.py
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import Optional
from core.security import get_current_user
from core.database import get_cart_collection

router = APIRouter(prefix="/cart", tags=["cart"])


class CartItemIn(BaseModel):
    title: str
    description: Optional[str] = None
    price: float
    originalPrice: Optional[float] = None
    weight: Optional[str] = None
    discount: Optional[int] = None
    rating: Optional[float] = None
    image: Optional[str] = None
    category: Optional[str] = None
    quantity: int = 1


class UpdateQuantityIn(BaseModel):
    title: str
    quantity: int


def serialize_cart(cart: dict) -> dict:
    cart["id"] = str(cart["_id"])
    del cart["_id"]
    return cart


# ── GET /cart ─────────────────────────────────────────────────────────────────
@router.get("/")
async def get_cart(current_user: dict = Depends(get_current_user)):
    """Get current user's cart."""
    carts = get_cart_collection()
    cart = await carts.find_one({"user_id": current_user["user_id"]})
    if not cart:
        return {"user_id": current_user["user_id"], "items": []}
    return serialize_cart(cart)


# ── POST /cart/add ────────────────────────────────────────────────────────────
@router.post("/add")
async def add_to_cart(
    item: CartItemIn,
    current_user: dict = Depends(get_current_user)
):
    """
    Add item to cart. If item already exists (matched by title),
    increments quantity — mirrors handleAddToCart in App.jsx.
    """
    carts = get_cart_collection()
    user_id = current_user["user_id"]
    cart = await carts.find_one({"user_id": user_id})

    if not cart:
        # Create new cart
        await carts.insert_one({
            "user_id": user_id,
            "items": [item.model_dump()]
        })
    else:
        items = cart.get("items", [])
        existing_idx = next(
            (i for i, x in enumerate(items) if x["title"] == item.title), None
        )
        if existing_idx is not None:
            items[existing_idx]["quantity"] += 1
        else:
            items.append(item.model_dump())
        await carts.update_one({"user_id": user_id}, {"$set": {"items": items}})

    updated = await carts.find_one({"user_id": user_id})
    return serialize_cart(updated)


# ── PUT /cart/quantity ────────────────────────────────────────────────────────
@router.put("/quantity")
async def update_quantity(
    body: UpdateQuantityIn,
    current_user: dict = Depends(get_current_user)
):
    """Update item quantity. If quantity <= 0, removes the item."""
    carts = get_cart_collection()
    user_id = current_user["user_id"]
    cart = await carts.find_one({"user_id": user_id})
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")

    items = cart.get("items", [])
    if body.quantity <= 0:
        items = [x for x in items if x["title"] != body.title]
    else:
        for item in items:
            if item["title"] == body.title:
                item["quantity"] = body.quantity
                break

    await carts.update_one({"user_id": user_id}, {"$set": {"items": items}})
    updated = await carts.find_one({"user_id": user_id})
    return serialize_cart(updated)


# ── DELETE /cart/item/{title} ─────────────────────────────────────────────────
@router.delete("/item/{title}")
async def remove_item(title: str, current_user: dict = Depends(get_current_user)):
    """Remove a specific item from cart by title."""
    carts = get_cart_collection()
    user_id = current_user["user_id"]
    cart = await carts.find_one({"user_id": user_id})
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")

    items = [x for x in cart.get("items", []) if x["title"] != title]
    await carts.update_one({"user_id": user_id}, {"$set": {"items": items}})
    return {"message": f"'{title}' removed from cart"}


# ── DELETE /cart ──────────────────────────────────────────────────────────────
@router.delete("/")
async def clear_cart(current_user: dict = Depends(get_current_user)):
    """Clear entire cart — mirrors clearCart in App.jsx."""
    carts = get_cart_collection()
    await carts.update_one(
        {"user_id": current_user["user_id"]},
        {"$set": {"items": []}}
    )
    return {"message": "Cart cleared"}
