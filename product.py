# models/product.py
from pydantic import BaseModel
from typing import Optional


class Product(BaseModel):
    id: Optional[str] = None
    title: str
    description: str
    price: float
    originalPrice: float
    weight: str
    discount: int
    rating: float
    image: str          # URL or asset path
    category: str       # "Fruits" | "Vegetables" | "Grains"
