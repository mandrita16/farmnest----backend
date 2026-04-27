# routes/orders.py
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from bson import ObjectId
import time

from core.security import get_current_user
from core.database import get_orders_collection, get_cart_collection

router = APIRouter(prefix="/orders", tags=["orders"])


class CartItemIn(BaseModel):
    title: str
    price: float
    quantity: int
    image: Optional[str] = None


class DeliveryAddressIn(BaseModel):
    name: str
    email: str
    phone: str
    address: str
    city: str
    pincode: str


class PlaceOrderIn(BaseModel):
    cartItems: List[CartItemIn]
    formData: DeliveryAddressIn
    subtotal: float
    shipping: float
    tax: float
    tip: float = 0.0
    total: float
    paymentMethod: str = "upi"


def serialize_order(o: dict) -> dict:
    o["id"] = str(o["_id"])
    del o["_id"]
    if isinstance(o.get("date"), datetime):
        o["date"] = o["date"].isoformat()
    return o


# ── POST /orders ──────────────────────────────────────────────────────────────
@router.post("/")
async def place_order(
    body: PlaceOrderIn,
    current_user: dict = Depends(get_current_user)
):
    """
    Place a new order. Generates orderId matching frontend format.
    Clears the user's cart after successful order placement.
    """
    orders = get_orders_collection()
    user_id = current_user["user_id"]

    # Generate orderId matching frontend format: ORD-{timestamp}
    order_id = f"ORD-{int(time.time() * 1000)}"

    order_doc = {
        "orderId": order_id,
        "user_id": user_id,
        "cartItems": [item.model_dump() for item in body.cartItems],
        "formData": body.formData.model_dump(),
        "subtotal": body.subtotal,
        "shipping": body.shipping,
        "tax": body.tax,
        "tip": body.tip,
        "total": body.total,
        "paymentMethod": body.paymentMethod,
        "status": "confirmed",
        "date": datetime.utcnow(),
    }

    result = await orders.insert_one(order_doc)

    # Clear cart after order
    carts = get_cart_collection()
    await carts.update_one({"user_id": user_id}, {"$set": {"items": []}})

    order_doc["id"] = str(result.inserted_id)
    order_doc["date"] = order_doc["date"].isoformat()
    del order_doc["_id"] if "_id" in order_doc else None

    return {"message": "Order placed successfully", "order": order_doc}


# ── GET /orders ───────────────────────────────────────────────────────────────
@router.get("/")
async def get_orders(current_user: dict = Depends(get_current_user)):
    """Get all orders for current user, newest first."""
    orders = get_orders_collection()
    user_orders = await orders.find(
        {"user_id": current_user["user_id"]}
    ).sort("date", -1).to_list(length=100)

    return [serialize_order(o) for o in user_orders]


# ── GET /orders/{order_id} ────────────────────────────────────────────────────
@router.get("/{order_id}")
async def get_order(order_id: str, current_user: dict = Depends(get_current_user)):
    """Get single order by orderId string (e.g. ORD-1777131206390)."""
    orders = get_orders_collection()
    order = await orders.find_one({
        "orderId": order_id,
        "user_id": current_user["user_id"]
    })
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return serialize_order(order)


# ── PATCH /orders/{order_id}/status ──────────────────────────────────────────
@router.patch("/{order_id}/status")
async def update_order_status(
    order_id: str,
    status: str,
    current_user: dict = Depends(get_current_user)
):
    """
    Update order status: confirmed → packed → on_way → delivered.
    In production this would be called by the delivery system.
    """
    valid_statuses = ["confirmed", "packed", "on_way", "delivered"]
    if status not in valid_statuses:
        raise HTTPException(
            status_code=400,
            detail=f"Invalid status. Must be one of: {valid_statuses}"
        )

    orders = get_orders_collection()
    result = await orders.update_one(
        {"orderId": order_id, "user_id": current_user["user_id"]},
        {"$set": {"status": status}}
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Order not found")

    return {"message": f"Order status updated to '{status}'"}


# ── DELETE /orders/{order_id} ─────────────────────────────────────────────────
@router.delete("/{order_id}")
async def delete_order(order_id: str, current_user: dict = Depends(get_current_user)):
    """Delete an order — mirrors onDelete in Orders.jsx."""
    orders = get_orders_collection()
    result = await orders.delete_one({
        "orderId": order_id,
        "user_id": current_user["user_id"]
    })
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"message": f"Order {order_id} deleted"}
