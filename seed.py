# seed.py
# Run once: python seed.py
# Seeds all 17 products from home.jsx into MongoDB

import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "farmnest")

# ── All 17 products from home.jsx ─────────────────────────────────────────────
# Images use Unsplash URLs (local assets won't be accessible from backend)
PRODUCTS = [
    {
        "title": "Guava",
        "description": "Enjoy the crisp texture and subtly sweet flavor of our farm-fresh guavas.",
        "price": 100, "originalPrice": 120, "weight": "1 kg",
        "discount": 16, "rating": 4.5, "category": "Fruits",
        "image": "https://images.unsplash.com/photo-1536511132770-e5058c7e8c46?w=400&h=300&fit=crop",
    },
    {
        "title": "Sugarcane",
        "description": "Fresh, high-quality sugarcane straight from the farm.",
        "price": 200, "originalPrice": 220, "weight": "1 Bundle",
        "discount": 9, "rating": 4.2, "category": "Grains",
        "image": "https://images.unsplash.com/photo-1609340190994-9b5e4ded1e62?w=400&h=300&fit=crop",
    },
    {
        "title": "Carrot",
        "description": "A crunchy, sweet root vegetable rich in vitamin A.",
        "price": 100, "originalPrice": 150, "weight": "500 g",
        "discount": 33, "rating": 4.8, "category": "Vegetables",
        "image": "https://images.unsplash.com/photo-1598170845058-32b9d6a5da37?w=400&h=300&fit=crop",
    },
    {
        "title": "Cauliflower",
        "description": "Fresh cauliflower perfect for curries and stir-fry dishes.",
        "price": 80, "originalPrice": 100, "weight": "1 pc",
        "discount": 20, "rating": 4.1, "category": "Vegetables",
        "image": "https://images.unsplash.com/photo-1568584711075-3d021a7c3ca3?w=400&h=300&fit=crop",
    },
    {
        "title": "Rice",
        "description": "Organic white rice straight from the paddy fields.",
        "price": 60, "originalPrice": 80, "weight": "1 kg",
        "discount": 25, "rating": 4.6, "category": "Grains",
        "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400&h=300&fit=crop",
    },
    {
        "title": "Onion",
        "description": "Red onions with great flavor, harvested locally.",
        "price": 90, "originalPrice": 110, "weight": "1 kg",
        "discount": 18, "rating": 4.3, "category": "Vegetables",
        "image": "https://images.unsplash.com/photo-1518977956812-cd3dbadaaf31?w=400&h=300&fit=crop",
    },
    {
        "title": "Coconut",
        "description": "Fresh tender coconut for a refreshing drink.",
        "price": 40, "originalPrice": 50, "weight": "1 pc",
        "discount": 20, "rating": 4.7, "category": "Fruits",
        "image": "https://images.unsplash.com/photo-1580984969071-a8da5656c2fb?w=400&h=300&fit=crop",
    },
    {
        "title": "Apple",
        "description": "Crisp and sweet red apples from the hills.",
        "price": 150, "originalPrice": 180, "weight": "1 kg",
        "discount": 16, "rating": 4.9, "category": "Fruits",
        "image": "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?w=400&h=300&fit=crop",
    },
    {
        "title": "Potato",
        "description": "Fresh and versatile farm potatoes.",
        "price": 40, "originalPrice": 50, "weight": "1 kg",
        "discount": 20, "rating": 4.5, "category": "Vegetables",
        "image": "https://images.unsplash.com/photo-1518977676601-b53f82aba655?w=400&h=300&fit=crop",
    },
    {
        "title": "Tomato",
        "description": "Juicy, ripe red tomatoes.",
        "price": 60, "originalPrice": 80, "weight": "1 kg",
        "discount": 25, "rating": 4.6, "category": "Vegetables",
        "image": "https://images.unsplash.com/photo-1546470427-e26264be0b0d?w=400&h=300&fit=crop",
    },
    {
        "title": "Banana",
        "description": "Sweet and nutritious yellow bananas.",
        "price": 50, "originalPrice": 60, "weight": "1 Dozen",
        "discount": 16, "rating": 4.8, "category": "Fruits",
        "image": "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=400&h=300&fit=crop",
    },
    {
        "title": "Mango",
        "description": "Delicious seasonal mangoes.",
        "price": 150, "originalPrice": 200, "weight": "1 kg",
        "discount": 25, "rating": 4.9, "category": "Fruits",
        "image": "https://images.unsplash.com/photo-1553279768-865429fa0078?w=400&h=300&fit=crop",
    },
    {
        "title": "Spinach",
        "description": "Fresh, organic green spinach leaves.",
        "price": 30, "originalPrice": 40, "weight": "250 g",
        "discount": 25, "rating": 4.4, "category": "Vegetables",
        "image": "https://images.unsplash.com/photo-1576045057995-568f588f82fb?w=400&h=300&fit=crop",
    },
    {
        "title": "Cabbage",
        "description": "Crisp green cabbage for your healthy diet.",
        "price": 35, "originalPrice": 45, "weight": "1 pc",
        "discount": 22, "rating": 4.2, "category": "Vegetables",
        "image": "https://images.unsplash.com/photo-1594282486552-05b4d80fbb9f?w=400&h=300&fit=crop",
    },
    {
        "title": "Green Apple",
        "description": "Tangy and crunchy green Granny Smith apples.",
        "price": 180, "originalPrice": 220, "weight": "1 kg",
        "discount": 18, "rating": 4.6, "category": "Fruits",
        "image": "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?w=400&h=300&fit=crop",
    },
    {
        "title": "Avocado",
        "description": "Creamy and soft, great for spreads or salads.",
        "price": 95, "originalPrice": 119, "weight": "1 pc",
        "discount": 20, "rating": 4.7, "category": "Fruits",
        "image": "https://images.unsplash.com/photo-1523049673857-eb18f1d7b578?w=400&h=300&fit=crop",
    },
    {
        "title": "Coconut Water",
        "description": "Refreshing natural coconut water, never from concentrate.",
        "price": 80, "originalPrice": 100, "weight": "1 pc (Big)",
        "discount": 20, "rating": 4.8, "category": "Fruits",
        "image": "https://images.unsplash.com/photo-1545631757-8b849e16e839?w=400&h=300&fit=crop",
    },
]


async def seed():
    client = AsyncIOMotorClient(MONGODB_URL)
    db = client[DATABASE_NAME]
    collection = db["products"]

    # Clear existing products
    await collection.delete_many({})
    print("🗑️  Cleared existing products")

    # Insert all products
    result = await collection.insert_many(PRODUCTS)
    print(f"✅ Seeded {len(result.inserted_ids)} products into '{DATABASE_NAME}.products'")

    # Create indexes
    await collection.create_index("title")
    await collection.create_index("category")
    await collection.create_index("price")
    print("📑 Indexes created")

    client.close()


if __name__ == "__main__":
    asyncio.run(seed())
