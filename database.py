# core/database.py
from motor.motor_asyncio import AsyncIOMotorClient
from .config import settings

client: AsyncIOMotorClient = None


async def connect_db():
    global client
    client = AsyncIOMotorClient(settings.MONGODB_URL)
    print(f"✅ Connected to MongoDB: {settings.DATABASE_NAME}")


async def close_db():
    global client
    if client:
        client.close()
        print("🔌 MongoDB connection closed")


def get_db():
    return client[settings.DATABASE_NAME]


# ── Collection helpers ───────────────────────────────────────────────────────
def get_users_collection():
    return get_db()["users"]

def get_products_collection():
    return get_db()["products"]

def get_orders_collection():
    return get_db()["orders"]

def get_cart_collection():
    return get_db()["carts"]

def get_addresses_collection():
    return get_db()["addresses"]
