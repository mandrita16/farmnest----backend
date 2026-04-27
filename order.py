# models/order.py
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class CartItemSnapshot(BaseModel):
    title: str
    price: float
    quantity: int
    image: Optional[str] = None


class DeliveryAddress(BaseModel):
    name: str
    email: str
    phone: str
    address: str
    city: str
    pincode: str


class Order(BaseModel):
    id: Optional[str] = None
    orderId: str                        # e.g. "ORD-1777131206390"
    user_id: str
    cartItems: List[CartItemSnapshot]
    formData: DeliveryAddress
    subtotal: float
    shipping: float
    tax: float
    tip: float = 0.0
    total: float
    paymentMethod: str = "upi"          # "upi" | "card" | "cod"
    status: str = "confirmed"           # confirmed | packed | on_way | delivered
    date: datetime = datetime.utcnow()
