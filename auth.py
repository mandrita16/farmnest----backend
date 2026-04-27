# routes/auth.py
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel
from datetime import datetime
from bson import ObjectId

from core.config import settings
from core.security import (
    create_access_token,
    exchange_google_code,
    get_google_user_info,
    get_current_user,
)
from core.database import get_users_collection

router = APIRouter(prefix="/auth", tags=["auth"])


class GoogleCallbackRequest(BaseModel):
    code: str
    redirect_uri: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: dict


# ── GET /auth/google/url ─────────────────────────────────────────────────────
@router.get("/google/url")
async def google_auth_url(redirect_uri: str):
    """
    Returns the Google OAuth authorization URL.
    Frontend redirects user here to start OAuth flow.
    """
    params = {
        "client_id": settings.GOOGLE_CLIENT_ID,
        "redirect_uri": redirect_uri,
        "response_type": "code",
        "scope": "openid email profile",
        "access_type": "offline",
        "prompt": "select_account",
    }
    query = "&".join(f"{k}={v}" for k, v in params.items())
    return {"url": f"https://accounts.google.com/o/oauth2/v2/auth?{query}"}


# ── POST /auth/google/callback ───────────────────────────────────────────────
@router.post("/google/callback", response_model=TokenResponse)
async def google_callback(body: GoogleCallbackRequest):
    """
    Exchange Google auth code for tokens.
    Creates or updates user in MongoDB.
    Returns a Farmnest JWT.
    """
    # 1. Exchange code for Google tokens
    try:
        token_data = await exchange_google_code(body.code, body.redirect_uri)
    except Exception:
        raise HTTPException(status_code=400, detail="Failed to exchange Google code")

    google_access_token = token_data.get("access_token")
    if not google_access_token:
        raise HTTPException(status_code=400, detail="No access token from Google")

    # 2. Fetch user info from Google
    try:
        google_user = await get_google_user_info(google_access_token)
    except Exception:
        raise HTTPException(status_code=400, detail="Failed to fetch Google user info")

    # 3. Upsert user in MongoDB
    users = get_users_collection()
    existing = await users.find_one({"google_id": google_user["id"]})

    now = datetime.utcnow()
    user_doc = {
        "google_id": google_user["id"],
        "email": google_user["email"],
        "name": google_user.get("name", ""),
        "picture": google_user.get("picture", ""),
        "updated_at": now,
    }

    if existing:
        await users.update_one(
            {"google_id": google_user["id"]},
            {"$set": user_doc}
        )
        user_id = str(existing["_id"])
    else:
        user_doc["created_at"] = now
        result = await users.insert_one(user_doc)
        user_id = str(result.inserted_id)

    # 4. Issue Farmnest JWT
    token = create_access_token({
        "sub": user_id,
        "email": google_user["email"],
        "name": google_user.get("name", ""),
    })

    return TokenResponse(
        access_token=token,
        user={
            "id": user_id,
            "email": google_user["email"],
            "name": google_user.get("name", ""),
            "picture": google_user.get("picture", ""),
        }
    )


# ── GET /auth/me ─────────────────────────────────────────────────────────────
@router.get("/me")
async def get_me(current_user: dict = Depends(get_current_user)):
    """Returns current authenticated user info."""
    users = get_users_collection()
    user = await users.find_one({"_id": ObjectId(current_user["user_id"])})
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    user["id"] = str(user["_id"])
    del user["_id"]
    return user
